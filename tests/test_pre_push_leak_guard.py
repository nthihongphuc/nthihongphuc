"""Comprehensive pytest suite for scripts/pre_push_leak_guard.py."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.pre_push_leak_guard import (
    FindingCategory,
    ScanConfig,
    is_placeholder_value,
    load_blocklist_file,
    main,
    mask_value,
    scan_repository,
)


def _ip(*octets: int) -> str:
    """Build an IPv4 string dynamically so the test file itself stays self-scan clean."""
    return ".".join(str(o) for o in octets)


def _join(*parts: str) -> str:
    """Join synthetic secret fragments dynamically for clean self-scanning."""
    return "".join(parts)


class TestCleanRepository:
    """Verify that realistic, properly sanitized DBA repos pass with 0 findings."""

    def test_clean_dba_repo_passes(self, tmp_path: Path) -> None:
        (tmp_path / ".env.example").write_text(
            "\n".join(
                [
                    "MSSQL_HOST=sql-src-01.local",
                    "MSSQL_USER=ro_auditor",
                    "MSSQL_PASSWORD=changeme_local_dev",
                    "PG_URI=postgresql://app_user:${PG_PASSWORD}@pg-target-01:5432/retail_demo",
                    "CLOUDINARY_URL=cloudinary://your_key:your_secret@demo_cloud",
                ]
            ),
            encoding="utf-8",
        )
        (tmp_path / "docker-compose.yml").write_text(
            "\n".join(
                [
                    "services:",
                    "  postgres:",
                    "    image: postgres:16",
                    "    environment:",
                    "      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}",
                    "    ports:",
                    f"      - '{_ip(127, 0, 0, 1)}:5432:5432'",
                ]
            ),
            encoding="utf-8",
        )
        (tmp_path / "app.py").write_text(
            "\n".join(
                [
                    "import os",
                    'DB_PASSWORD = os.getenv("DB_PASSWORD")',
                    'API_KEY = "your_api_key_here"',
                    f'DOC_IP = "{_ip(203, 0, 113, 42)}"',
                    'APP_VERSION = "1.2.3.4"',
                ]
            ),
            encoding="utf-8",
        )

        result = scan_repository(ScanConfig(target_dir=tmp_path))

        assert result.passed is True
        assert result.files_scanned == 3
        assert result.findings == []

    def test_cli_returns_zero_on_clean_repo(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        (tmp_path / "README.md").write_text("# Clean DBA Repo\n", encoding="utf-8")

        exit_code = main(["--target", str(tmp_path)])
        captured = capsys.readouterr()

        assert exit_code == 0
        assert "STATUS: PASS" in captured.out

    def test_default_ignored_directories_are_skipped(self, tmp_path: Path) -> None:
        git_dir = tmp_path / ".git"
        git_dir.mkdir()
        (git_dir / ".env").write_text("SECRET=should_be_ignored_in_git\n", encoding="utf-8")

        venv_dir = tmp_path / ".venv"
        venv_dir.mkdir()
        (venv_dir / "debug.log").write_text(f"host={_ip(10, 0, 0, 9)}\n", encoding="utf-8")

        (tmp_path / "ok.sql").write_text("SELECT 1;\n", encoding="utf-8")

        result = scan_repository(ScanConfig(target_dir=tmp_path))
        assert result.passed is True
        assert result.files_scanned == 1


class TestForbiddenFiles:
    """Verify detection of sensitive files, backups, keystores, and logs."""

    @pytest.mark.parametrize(
        "filename",
        [
            ".env",
            ".env.production",
            "retail_demo.bak",
            "nightly.backup",
            "tran_log.trn",
            "export.dmp",
            "passwords.kdbx",
            "airflow_run.log",
            "oauth.token",
            "id_rsa",
            "id_ed25519",
            "server.pem",
            "tls.key",
            "wallet.p12",
            ".pgpass",
            "tnsnames.ora",
            "credentials.json",
        ],
    )
    def test_flags_forbidden_filenames(self, tmp_path: Path, filename: str) -> None:
        (tmp_path / filename).write_text("placeholder content\n", encoding="utf-8")

        result = scan_repository(ScanConfig(target_dir=tmp_path))

        assert result.passed is False
        categories = {f.category for f in result.findings}
        assert FindingCategory.FORBIDDEN_FILE in categories
        assert any(f.path == filename for f in result.findings)

    def test_flags_binary_backup_file_by_filename(self, tmp_path: Path) -> None:
        (tmp_path / "full_db.bak").write_bytes(b"\x00\x01\x02SQLBAK\x00\xff")

        result = scan_repository(ScanConfig(target_dir=tmp_path))

        assert result.passed is False
        assert len(result.findings) == 1
        assert result.findings[0].category == FindingCategory.FORBIDDEN_FILE

    @pytest.mark.parametrize(
        "safe_env",
        [".env.example", ".env.sample", ".env.template", ".env.dist"],
    )
    def test_allows_safe_env_templates(self, tmp_path: Path, safe_env: str) -> None:
        (tmp_path / safe_env).write_text("DB_PASSWORD=changeme\n", encoding="utf-8")

        result = scan_repository(ScanConfig(target_dir=tmp_path))
        assert result.passed is True


class TestSecretDetection:
    """Verify detection of hardcoded credentials, API keys, and connection strings."""

    def test_detects_db_connection_uris_with_real_passwords(self, tmp_path: Path) -> None:
        secret_pwd = _join("Pr0d", "S3cr3t", "99!")
        (tmp_path / "config.py").write_text(
            f'PG_DSN = "postgresql://dba_admin:{secret_pwd}@pg-target-01:5432/retail_demo"\n',
            encoding="utf-8",
        )

        result = scan_repository(ScanConfig(target_dir=tmp_path))

        assert result.passed is False
        assert any(f.rule == "db_connection_uri" for f in result.findings)
        # Ensure raw secret is never exposed in the finding excerpt
        assert all(secret_pwd not in f.excerpt for f in result.findings)

    def test_detects_ado_odbc_password_parameter(self, tmp_path: Path) -> None:
        secret_pwd = _join("Sql", "Adm1n", "Pass42!")
        (tmp_path / "connect.ps1").write_text(
            f'$conn = "Server=sql-src-01;Database=retail_demo;User Id=sa;Password={secret_pwd};"\n',
            encoding="utf-8",
        )

        result = scan_repository(ScanConfig(target_dir=tmp_path))

        assert result.passed is False
        assert any(f.rule == "ado_odbc_password" for f in result.findings)
        assert all(secret_pwd not in f.excerpt for f in result.findings)

    def test_detects_cloudinary_url_with_real_secret(self, tmp_path: Path) -> None:
        cloud_secret = _join("Cl0ud", "Secr3t", "XYZ987")
        (tmp_path / "media.js").write_text(
            f'const url = "cloudinary://9876543210:{cloud_secret}@demo_media";\n',
            encoding="utf-8",
        )

        result = scan_repository(ScanConfig(target_dir=tmp_path))

        assert result.passed is False
        assert any(f.rule == "cloudinary_url" for f in result.findings)
        assert all(cloud_secret not in f.excerpt for f in result.findings)

    def test_detects_cloud_tokens_and_private_keys(self, tmp_path: Path) -> None:
        aws_key = _join("AKIA", "Z9X8C7V6B5N4M3K2")
        gh_pat = _join("ghp_", "A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8")
        pem_hdr = _join("-----BEGIN ", "RSA PRIVATE", " KEY-----")
        (tmp_path / "leaks.txt").write_text(
            "\n".join([f"aws={aws_key}", f"gh={gh_pat}", pem_hdr]),
            encoding="utf-8",
        )

        result = scan_repository(ScanConfig(target_dir=tmp_path))

        rules = {f.rule for f in result.findings}
        assert {"aws_access_key", "github_token", "private_key_block"}.issubset(rules)
        assert all(aws_key not in f.excerpt for f in result.findings)
        assert all(gh_pat not in f.excerpt for f in result.findings)

    def test_detects_generic_secret_assignment_and_ignores_placeholders(
        self, tmp_path: Path
    ) -> None:
        real_val = _join("V3ry", "Str0ng", "Key!88")
        (tmp_path / "settings.py").write_text(
            "\n".join(
                [
                    'SAFE_PWD = "changeme_please"',
                    'SAFE_TOKEN = "<your_token>"',
                    f'DB_PASSWORD = "{real_val}"',
                ]
            ),
            encoding="utf-8",
        )

        result = scan_repository(ScanConfig(target_dir=tmp_path))

        assert len(result.findings) == 1
        assert result.findings[0].category == FindingCategory.HARDCODED_SECRET
        assert result.findings[0].line_number == 3
        assert real_val not in result.findings[0].excerpt

    def test_ignores_python_kwarg_passthrough_but_catches_odbc_secret(
        self, tmp_path: Path
    ) -> None:
        real_pwd = _join("Odbc", "Secret", "99!")
        (tmp_path / "collector.py").write_text(
            "\n".join(
                [
                    "conn = connect(",
                    "    username=username,",
                    "    password=password,",
                    ")",
                ]
            ),
            encoding="utf-8",
        )
        clean_result = scan_repository(ScanConfig(target_dir=tmp_path))
        assert clean_result.passed is True

        (tmp_path / "bad_conn.py").write_text(
            f'CONN = "Server=sql-src-01;UID=app_ro;Password={real_pwd};Encrypt=yes"\n',
            encoding="utf-8",
        )
        bad_result = scan_repository(ScanConfig(target_dir=tmp_path))
        assert bad_result.passed is False
        assert any(f.rule == "ado_odbc_password" for f in bad_result.findings)
        assert all(real_pwd not in f.excerpt for f in bad_result.findings)


class TestPrivateIPDetection:
    """Verify RFC 1918 IPv4 detection without false positives on public/doc ranges."""

    def test_detects_all_three_rfc1918_ranges(self, tmp_path: Path) -> None:
        ip_10 = _ip(10, 24, 8, 15)
        ip_172_low = _ip(172, 16, 0, 44)
        ip_172_high = _ip(172, 31, 255, 10)
        ip_192 = _ip(192, 168, 10, 55)

        (tmp_path / "inventory.yaml").write_text(
            "\n".join(
                [
                    f"sql_primary: {ip_10}:1433",
                    f"pg_standby: {ip_172_low}",
                    f"oracle_node: {ip_172_high}",
                    f"jump_box: {ip_192}",
                ]
            ),
            encoding="utf-8",
        )

        result = scan_repository(ScanConfig(target_dir=tmp_path))

        assert result.passed is False
        detected_ips = {
            f.excerpt
            for f in result.findings
            if f.category == FindingCategory.PRIVATE_IP
        }
        assert detected_ips == {ip_10, ip_172_low, ip_172_high, ip_192}

    def test_ignores_loopback_rfc5737_and_non_private_172(self, tmp_path: Path) -> None:
        (tmp_path / "hosts.md").write_text(
            "\n".join(
                [
                    f"localhost: {_ip(127, 0, 0, 1)}",
                    f"doc_net_1: {_ip(192, 0, 2, 10)}",
                    f"doc_net_2: {_ip(198, 51, 100, 25)}",
                    f"doc_net_3: {_ip(203, 0, 113, 99)}",
                    f"public_below_172_16: {_ip(172, 15, 1, 1)}",
                    f"public_above_172_31: {_ip(172, 32, 1, 1)}",
                    "invalid_ip: 999.10.0.1",
                ]
            ),
            encoding="utf-8",
        )

        result = scan_repository(ScanConfig(target_dir=tmp_path))
        assert result.passed is True


class TestCustomBlocklist:
    """Verify external blocklist file & CLI keyword matching (zero hardcoded org names)."""

    def test_blocklist_file_detects_content_and_path_case_insensitively(
        self, tmp_path: Path
    ) -> None:
        repo_dir = tmp_path / "repo"
        repo_dir.mkdir()

        blocklist_file = tmp_path / "local-blocklist.txt"
        blocklist_file.write_text(
            "\n".join(
                [
                    "# Local-only confidential keywords (never commit)",
                    "acme_corp",
                    "legacy_erp_",
                    "",
                    "internal-host-09",
                ]
            ),
            encoding="utf-8",
        )

        (repo_dir / "acme_corp_notes.md").write_text("Clean body text\n", encoding="utf-8")
        (repo_dir / "query.sql").write_text(
            "SELECT * FROM LEGACY_ERP_ORDERS WHERE host = 'internal-host-09';\n",
            encoding="utf-8",
        )

        keywords = load_blocklist_file(blocklist_file)
        assert keywords == ["acme_corp", "legacy_erp_", "internal-host-09"]

        result = scan_repository(
            ScanConfig(target_dir=repo_dir, blocklist_keywords=tuple(keywords))
        )

        assert result.passed is False
        blocklist_findings = [
            f for f in result.findings if f.category == FindingCategory.BLOCKLIST_KEYWORD
        ]
        # 1 path match + 2 content matches
        assert len(blocklist_findings) == 3
        rules = {f.rule for f in blocklist_findings}
        assert rules == {"blocklist_path", "blocklist_content"}

    def test_identifier_boundary_vs_substring_matching(self, tmp_path: Path) -> None:
        (tmp_path / "schema.sql").write_text(
            "CREATE TABLE blacme_items (id INT); -- not exact token\n",
            encoding="utf-8",
        )

        # Default identifier-boundary mode should not falsely match 'acme' inside 'blacme'
        boundary_result = scan_repository(
            ScanConfig(target_dir=tmp_path, blocklist_keywords=("acme",))
        )
        assert boundary_result.passed is True

        # Substring mode should match it explicitly when requested
        substring_result = scan_repository(
            ScanConfig(
                target_dir=tmp_path,
                blocklist_keywords=("acme",),
                substring_blocklist=True,
            )
        )
        assert substring_result.passed is False
        assert substring_result.findings[0].category == FindingCategory.BLOCKLIST_KEYWORD


class TestCLIErgonomics:
    """Verify CLI flags, exit codes, JSON output, exclusions, and inline suppressions."""

    def test_cli_json_output_and_exit_code_1(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        (tmp_path / "host.ini").write_text(f"host={_ip(192, 168, 1, 20)}\n", encoding="utf-8")

        exit_code = main(["--target", str(tmp_path), "--format", "json"])
        captured = capsys.readouterr()

        assert exit_code == 1
        payload = json.loads(captured.out)
        assert payload["passed"] is False
        assert payload["finding_count"] == 1
        assert payload["findings"][0]["category"] == "PRIVATE_IP"

    def test_cli_exclude_and_inline_ignore_and_strict(self, tmp_path: Path) -> None:
        fixture_dir = tmp_path / "fixtures"
        fixture_dir.mkdir()
        (fixture_dir / "sample.log").write_text("ignored log\n", encoding="utf-8")

        (tmp_path / "doc.md").write_text(
            f"Lab IP: {_ip(10, 1, 2, 3)}  # leak-guard: ignore\n",
            encoding="utf-8",
        )

        # Excluded fixture + inline ignored line -> PASS
        assert main(["--target", str(tmp_path), "--exclude", "fixtures/*"]) == 0

        # --strict disables inline ignore -> FAIL
        assert (
            main(["--target", str(tmp_path), "--exclude", "fixtures/*", "--strict"])
            == 1
        )

    def test_cli_returns_2_on_missing_paths(self, tmp_path: Path) -> None:
        missing_dir = tmp_path / "does_not_exist"
        assert main(["--target", str(missing_dir)]) == 2

        missing_blocklist = tmp_path / "missing_blocklist.txt"
        assert (
            main(["--target", str(tmp_path), "--blocklist-file", str(missing_blocklist)])
            == 2
        )

    def test_helper_functions(self) -> None:
        assert mask_value("short") == "***REDACTED***"
        assert mask_value("LongSecretToken99") == "Lo***99"
        assert is_placeholder_value("${DB_PASSWORD}") is True
        assert is_placeholder_value("your_secret_here") is True
        assert is_placeholder_value(_join("Pr0d", "Pass", "91!")) is False
