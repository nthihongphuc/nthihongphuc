#!/usr/bin/env python3
"""Pre-Push Security & Data Leak Guard CLI.

Scans a target repository directory before pushing to GitHub and exits with
code 1 if any security or hygiene violation is detected:

1. Forbidden sensitive files (.env, *.bak, *.backup, *.kdbx, *.log, *.token, id_rsa, etc.)
2. Hardcoded credentials, API keys, private key blocks, and DB connection strings
3. Private RFC 1918 IPv4 addresses (10/8, 172.16/12, 192.168/16)
4. User-supplied custom blocklist keywords (loaded externally via CLI or file)

Zero external runtime dependencies (Python 3.10+ standard library only).
"""

from __future__ import annotations

import argparse
import fnmatch
import ipaddress
import json
import os
import re
import sys
from dataclasses import asdict, dataclass, field
from enum import Enum
from pathlib import Path
from typing import Iterable, Sequence

# Directories skipped during recursive traversal by default
DEFAULT_IGNORED_DIRS: frozenset[str] = frozenset(
    {
        ".git",
        ".hg",
        ".svn",
        "__pycache__",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        ".tox",
        ".venv",
        "venv",
        "env",
        "node_modules",
        "dist",
        "build",
    }
)

# Safe .env templates that are explicitly permitted in public repositories
SAFE_ENV_FILENAMES: frozenset[str] = frozenset(
    {
        ".env.example",
        ".env.sample",
        ".env.template",
        ".env.dist",
    }
)

# Exact lowercase filenames that should never be committed
FORBIDDEN_EXACT_FILENAMES: frozenset[str] = frozenset(
    {
        ".env",
        "id_rsa",
        "id_dsa",
        "id_ecdsa",
        "id_ed25519",
        ".pgpass",
        ".my.cnf",
        "tnsnames.ora",
        "sqlnet.ora",
        "wallet.sso",
        "cwallet.sso",
        "ewallet.p12",
        "secrets.json",
        "secrets.yaml",
        "secrets.yml",
        "credentials.json",
    }
)

# Case-insensitive glob patterns matched against basenames
FORBIDDEN_FILE_GLOBS: tuple[str, ...] = (
    ".env.*",
    "*.bak",
    "*.backup",
    "*.trn",
    "*.mdf",
    "*.ldf",
    "*.ndf",
    "*.dmp",
    "*.dump",
    "*.kdbx",
    "*.log",
    "*.token",
    "*.pem",
    "*.key",
    "*.p12",
    "*.pfx",
    "*.jks",
    "*.ppk",
    "id_rsa.*",
    "id_ed25519.*",
)

# RFC 1918 private IPv4 networks constructed without embedding literal private IPs
RFC1918_NETWORKS: tuple[ipaddress.IPv4Network, ...] = (
    ipaddress.IPv4Network((0x0A000000, 8)),   # 10/8
    ipaddress.IPv4Network((0xAC100000, 12)),  # 172.16/12
    ipaddress.IPv4Network((0xC0A80000, 16)),  # 192.168/16
)

INLINE_IGNORE_MARKER = "leak-guard: ignore"
MAX_TEXT_FILE_BYTES = 5 * 1024 * 1024  # 5 MiB safety cap for text scanning

# Regex patterns
IPV4_CANDIDATE_RE = re.compile(
    r"(?<![A-Za-z0-9.])(\d{1,3}(?:\.\d{1,3}){3})(?![A-Za-z0-9.])"
)

PRIVATE_KEY_BLOCK_RE = re.compile(
    r"-----BEGIN (?:RSA |DSA |EC |OPENSSH |PGP )?PRIVATE KEY-----"
)
AWS_ACCESS_KEY_RE = re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")
GITHUB_TOKEN_RE = re.compile(
    r"\b(?:ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{22,82}|gho_[A-Za-z0-9]{36})\b"
)
SLACK_TOKEN_RE = re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")
CLOUDINARY_URL_RE = re.compile(
    r"\bcloudinary://([^:\s'\"`]+):([^@\s'\"`]+)@([^\s'\"`]+)",
    re.IGNORECASE,
)
DB_URI_PASSWORD_RE = re.compile(
    r"\b(?:postgres(?:ql)?|mssql(?:\+pyodbc|\+pymssql)?|sqlserver|"
    r"mysql(?:\+pymysql)?|oracle(?:\+oracledb)?|mongodb(?:\+srv)?|redis|rediss)"
    r"://[^:\s/'\"`]+:([^@\s'\"`]+)@",
    re.IGNORECASE,
)
ADO_ODBC_PASSWORD_RE = re.compile(
    r"""(?ix)
    (?:^|[;\s,'"])
    (?:Password|Pwd)\s*=\s*
    (?:
        (['"])([^;'"]+)\1
        |
        ([^;'"\s,)}\]]+)
    )
    """
)
SECRET_ASSIGNMENT_RE = re.compile(
    r"""(?ix)
    (?:^|[\s,{(\['"])
    (
        (?:db|sql|pg|postgres|mssql|oracle|sa|admin|app|redis|smtp|cloudinary)?
        _?
        (?:password|passwd|pwd|api_?key|api_?secret|secret_?key|access_?token|
           auth_?token|client_?secret|private_?key)
    )
    ['"]?
    \s*[:=]\s*
    (?:
        (['"])([^'"]{1,256})\2
        |
        ([^\s#,;)}\]]{1,256})
    )
    """
)

# Tokens that clearly indicate non-secret placeholders or documentation examples
PLACEHOLDER_SUBSTRINGS: tuple[str, ...] = (
    "changeme",
    "change_me",
    "change-me",
    "replace_me",
    "replace-me",
    "placeholder",
    "your_",
    "your-",
    "<your",
    "example",
    "sample",
    "dummy",
    "fake",
    "mock",
    "redacted",
    "masked",
    "strong_password",
    "secret_here",
    "password_here",
    "token_here",
    "key_here",
    "xxx",
    "***",
)

PLACEHOLDER_EXACT: frozenset[str] = frozenset(
    {
        "",
        "none",
        "null",
        "nil",
        "true",
        "false",
        "todo",
        "tbd",
        "str",
        "string",
        "int",
        "bool",
        "dict",
        "list",
        "optional",
        "any",
        "object",
        "password",
        "passwd",
        "pwd",
        "secret",
        "token",
        "apikey",
        "api_key",
    }
)


class FindingCategory(str, Enum):
    """High-level categories reported by the scanner."""

    FORBIDDEN_FILE = "FORBIDDEN_FILE"
    HARDCODED_SECRET = "HARDCODED_SECRET"
    PRIVATE_IP = "PRIVATE_IP"
    BLOCKLIST_KEYWORD = "BLOCKLIST_KEYWORD"


@dataclass(frozen=True)
class Finding:
    """Single security or hygiene violation detected during a scan."""

    category: FindingCategory
    rule: str
    path: str
    line_number: int | None
    message: str
    excerpt: str = ""

    def to_dict(self) -> dict[str, object]:
        data = asdict(self)
        data["category"] = self.category.value
        return data


@dataclass
class ScanConfig:
    """Runtime configuration for scanning a repository directory."""

    target_dir: Path
    blocklist_keywords: tuple[str, ...] = ()
    substring_blocklist: bool = False
    exclude_globs: tuple[str, ...] = ()
    ignored_dirs: frozenset[str] = DEFAULT_IGNORED_DIRS
    strict: bool = False


@dataclass
class ScanResult:
    """Aggregated outcome of scanning a directory."""

    target_dir: str
    files_scanned: int = 0
    findings: list[Finding] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return len(self.findings) == 0


def mask_value(raw: str) -> str:
    """Mask sensitive values so raw secrets are never printed to terminal or CI logs."""
    cleaned = raw.strip()
    if len(cleaned) <= 6:
        return "***REDACTED***"
    return f"{cleaned[:2]}***{cleaned[-2:]}"


def is_placeholder_value(value: str, *, is_quoted: bool = True) -> bool:
    """Return True if a candidate credential value is clearly a safe placeholder."""
    stripped = value.strip()
    if not stripped:
        return True

    # Variable interpolations & template expressions
    if stripped.startswith(("$", "${", "{{", "{", "<", "%", "@")):
        return True
    if stripped.endswith(("}", ">", "%")):
        return True

    # Unquoted code expressions (e.g., os.getenv("DB_PASSWORD"), settings.password)
    if not is_quoted:
        if "(" in stripped or ")" in stripped or stripped.startswith(("os.", "env.", "self.", "cfg.", "config.")):
            return True

    lowered = stripped.lower()
    if lowered in PLACEHOLDER_EXACT:
        return True

    if any(token in lowered for token in PLACEHOLDER_SUBSTRINGS):
        return True

    # Repeated single character (e.g., "********" or "000000")
    if len(set(stripped)) == 1:
        return True

    return False


def load_blocklist_file(path: Path) -> list[str]:
    """Load blocklist keywords from an external text file (one keyword per line)."""
    if not path.is_file():
        raise FileNotFoundError(f"Blocklist file not found: {path}")

    keywords: list[str] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        keywords.append(line)
    return keywords


def compile_blocklist_patterns(
    keywords: Iterable[str],
    *,
    substring: bool = False,
) -> list[tuple[str, re.Pattern[str]]]:
    """Compile case-insensitive regex patterns for user-supplied blocklist terms."""
    compiled: list[tuple[str, re.Pattern[str]]] = []
    seen: set[str] = set()
    for raw_kw in keywords:
        kw = raw_kw.strip()
        if not kw:
            continue
        lowered = kw.lower()
        if lowered in seen:
            continue
        seen.add(lowered)

        escaped = re.escape(kw)
        if substring:
            pattern_str = escaped
        else:
            left = r"(?<![A-Za-z0-9])" if kw[0].isalnum() else ""
            right = r"(?![A-Za-z0-9])" if kw[-1].isalnum() else ""
            pattern_str = f"{left}{escaped}{right}"
        compiled.append((kw, re.compile(pattern_str, re.IGNORECASE)))
    return compiled


def is_forbidden_filename(filename: str) -> str | None:
    """Return matching rule string if the filename is forbidden, else None."""
    lower = filename.lower()
    if lower in SAFE_ENV_FILENAMES:
        return None
    if lower in FORBIDDEN_EXACT_FILENAMES:
        return f"exact:{lower}"
    for pattern in FORBIDDEN_FILE_GLOBS:
        if fnmatch.fnmatch(lower, pattern):
            return f"glob:{pattern}"
    return None


def is_excluded(rel_posix_path: str, exclude_globs: Sequence[str]) -> bool:
    """Return True if a relative POSIX path matches any user-supplied exclude glob."""
    for pattern in exclude_globs:
        if fnmatch.fnmatch(rel_posix_path, pattern) or fnmatch.fnmatch(
            Path(rel_posix_path).name, pattern
        ):
            return True
    return False


def is_binary_file(path: Path) -> bool:
    """Heuristically check whether a file is binary by inspecting the first chunk."""
    try:
        with path.open("rb") as handle:
            chunk = handle.read(4096)
    except OSError:
        return True
    return b"\x00" in chunk


def _scan_line_for_secrets(
    line: str,
    rel_path: str,
    line_number: int,
) -> list[Finding]:
    """Inspect a single line of text for hardcoded credentials and secret tokens."""
    findings: list[Finding] = []

    if PRIVATE_KEY_BLOCK_RE.search(line):
        findings.append(
            Finding(
                category=FindingCategory.HARDCODED_SECRET,
                rule="private_key_block",
                path=rel_path,
                line_number=line_number,
                message="Embedded private key block detected.",
                excerpt="-----BEGIN ... PRIVATE KEY-----",
            )
        )

    for match in AWS_ACCESS_KEY_RE.finditer(line):
        findings.append(
            Finding(
                category=FindingCategory.HARDCODED_SECRET,
                rule="aws_access_key",
                path=rel_path,
                line_number=line_number,
                message="Potential AWS Access Key ID detected.",
                excerpt=mask_value(match.group(0)),
            )
        )

    for match in GITHUB_TOKEN_RE.finditer(line):
        findings.append(
            Finding(
                category=FindingCategory.HARDCODED_SECRET,
                rule="github_token",
                path=rel_path,
                line_number=line_number,
                message="Potential GitHub access token detected.",
                excerpt=mask_value(match.group(0)),
            )
        )

    for match in SLACK_TOKEN_RE.finditer(line):
        findings.append(
            Finding(
                category=FindingCategory.HARDCODED_SECRET,
                rule="slack_token",
                path=rel_path,
                line_number=line_number,
                message="Potential Slack token detected.",
                excerpt=mask_value(match.group(0)),
            )
        )

    for match in CLOUDINARY_URL_RE.finditer(line):
        secret_part = match.group(2)
        if not is_placeholder_value(secret_part, is_quoted=True):
            findings.append(
                Finding(
                    category=FindingCategory.HARDCODED_SECRET,
                    rule="cloudinary_url",
                    path=rel_path,
                    line_number=line_number,
                    message="Cloudinary URL with embedded API secret detected.",
                    excerpt=f"cloudinary://***:{mask_value(secret_part)}@***",
                )
            )

    for match in DB_URI_PASSWORD_RE.finditer(line):
        password_val = match.group(1)
        if not is_placeholder_value(password_val, is_quoted=True):
            findings.append(
                Finding(
                    category=FindingCategory.HARDCODED_SECRET,
                    rule="db_connection_uri",
                    path=rel_path,
                    line_number=line_number,
                    message="Database connection URI contains an embedded password.",
                    excerpt=f"password={mask_value(password_val)}",
                )
            )

    for match in ADO_ODBC_PASSWORD_RE.finditer(line):
        quote_char = match.group(1)
        password_val = match.group(2) if quote_char else (match.group(3) or "")
        if len(password_val) >= 4 and not is_placeholder_value(
            password_val, is_quoted=bool(quote_char)
        ):
            findings.append(
                Finding(
                    category=FindingCategory.HARDCODED_SECRET,
                    rule="ado_odbc_password",
                    path=rel_path,
                    line_number=line_number,
                    message="Connection string contains a hardcoded Password/Pwd parameter.",
                    excerpt=f"Password={mask_value(password_val)}",
                )
            )

    # Avoid duplicate assignment alerts when already flagged by URI/ADO/Cloudinary rules
    if not findings:
        for match in SECRET_ASSIGNMENT_RE.finditer(line):
            key_name = match.group(1)
            quoted_val = match.group(3)
            unquoted_val = match.group(4)
            is_quoted = quoted_val is not None
            candidate = quoted_val if is_quoted else (unquoted_val or "")

            if len(candidate) < 6:
                continue
            if is_placeholder_value(candidate, is_quoted=is_quoted):
                continue

            findings.append(
                Finding(
                    category=FindingCategory.HARDCODED_SECRET,
                    rule="secret_assignment",
                    path=rel_path,
                    line_number=line_number,
                    message=f"Potential hardcoded credential assigned to '{key_name}'.",
                    excerpt=f"{key_name}={mask_value(candidate)}",
                )
            )

    return findings


def _scan_line_for_private_ips(
    line: str,
    rel_path: str,
    line_number: int,
) -> list[Finding]:
    """Inspect a single line of text for private RFC 1918 IPv4 addresses."""
    findings: list[Finding] = []
    for match in IPV4_CANDIDATE_RE.finditer(line):
        candidate = match.group(1)
        try:
            addr = ipaddress.IPv4Address(candidate)
        except ipaddress.AddressValueError:
            continue
        if any(addr in network for network in RFC1918_NETWORKS):
            findings.append(
                Finding(
                    category=FindingCategory.PRIVATE_IP,
                    rule="rfc1918_ipv4",
                    path=rel_path,
                    line_number=line_number,
                    message="Private RFC 1918 IPv4 address detected.",
                    excerpt=candidate,
                )
            )
    return findings


def scan_repository(config: ScanConfig) -> ScanResult:
    """Recursively scan target_dir according to ScanConfig and return ScanResult."""
    root = config.target_dir.resolve()
    if not root.exists() or not root.is_dir():
        raise NotADirectoryError(f"Target path is not a valid directory: {root}")

    blocklist_patterns = compile_blocklist_patterns(
        config.blocklist_keywords,
        substring=config.substring_blocklist,
    )
    result = ScanResult(target_dir=str(root))

    for dirpath, dirnames, filenames in os.walk(root):
        # Prune ignored directories in-place (sorted for deterministic traversal)
        dirnames[:] = sorted(
            d
            for d in dirnames
            if d not in config.ignored_dirs
            and not is_excluded(
                (Path(dirpath) / d).relative_to(root).as_posix(),
                config.exclude_globs,
            )
        )

        for filename in sorted(filenames):
            full_path = Path(dirpath) / filename
            rel_path = full_path.relative_to(root).as_posix()

            if is_excluded(rel_path, config.exclude_globs):
                continue

            result.files_scanned += 1

            # 1. Forbidden file name / extension check
            forbidden_rule = is_forbidden_filename(filename)
            if forbidden_rule is not None:
                result.findings.append(
                    Finding(
                        category=FindingCategory.FORBIDDEN_FILE,
                        rule=forbidden_rule,
                        path=rel_path,
                        line_number=None,
                        message=f"Sensitive or disallowed file detected: '{filename}'.",
                        excerpt=rel_path,
                    )
                )

            # 2. Blocklist check against file path itself
            for keyword, pattern in blocklist_patterns:
                if pattern.search(rel_path):
                    result.findings.append(
                        Finding(
                            category=FindingCategory.BLOCKLIST_KEYWORD,
                            rule="blocklist_path",
                            path=rel_path,
                            line_number=None,
                            message="File path matches a configured blocklist keyword.",
                            excerpt=f"matched_rule={mask_value(keyword)}",
                        )
                    )

            # Skip content scanning for oversized or binary files
            try:
                if full_path.stat().st_size > MAX_TEXT_FILE_BYTES:
                    continue
            except OSError:
                continue

            if is_binary_file(full_path):
                continue

            try:
                content = full_path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue

            for line_num, line in enumerate(content.splitlines(), start=1):
                if not config.strict and INLINE_IGNORE_MARKER in line:
                    continue

                # 3. Hardcoded secrets & connection strings
                result.findings.extend(
                    _scan_line_for_secrets(line, rel_path, line_num)
                )

                # 4. Private RFC 1918 IPv4 addresses
                result.findings.extend(
                    _scan_line_for_private_ips(line, rel_path, line_num)
                )

                # 5. Custom blocklist keywords inside file content
                for keyword, pattern in blocklist_patterns:
                    if pattern.search(line):
                        result.findings.append(
                            Finding(
                                category=FindingCategory.BLOCKLIST_KEYWORD,
                                rule="blocklist_content",
                                path=rel_path,
                                line_number=line_num,
                                message="File content matches a configured blocklist keyword.",
                                excerpt=f"matched_rule={mask_value(keyword)}",
                            )
                        )

    return result


def format_text_report(result: ScanResult) -> str:
    """Format a ScanResult as a concise human-readable terminal report."""
    lines: list[str] = [
        f"Pre-Push Leak Guard Report | Target: {result.target_dir}",
        f"Files scanned: {result.files_scanned} | Findings: {len(result.findings)}",
    ]

    if result.passed:
        lines.append("STATUS: PASS (0 security or hygiene issues detected)")
        return "\n".join(lines)

    lines.append("STATUS: FAIL (push blocked — resolve findings below before pushing)")
    lines.append("-" * 78)
    for idx, finding in enumerate(result.findings, start=1):
        location = (
            f"{finding.path}:{finding.line_number}"
            if finding.line_number is not None
            else finding.path
        )
        lines.append(
            f"[{idx}] {finding.category.value} ({finding.rule}) -> {location}"
        )
        lines.append(f"    Reason : {finding.message}")
        if finding.excerpt:
            lines.append(f"    Excerpt: {finding.excerpt}")
    return "\n".join(lines)


def format_json_report(result: ScanResult) -> str:
    """Format a ScanResult as structured JSON for CI pipelines."""
    payload = {
        "target_dir": result.target_dir,
        "files_scanned": result.files_scanned,
        "passed": result.passed,
        "finding_count": len(result.findings),
        "findings": [f.to_dict() for f in result.findings],
    }
    return json.dumps(payload, indent=2)


def build_arg_parser() -> argparse.ArgumentParser:
    """Construct the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="pre_push_leak_guard",
        description=(
            "Scan a repository directory before pushing to GitHub for sensitive files, "
            "hardcoded credentials, private RFC 1918 IPv4 addresses, and custom blocklist terms."
        ),
    )
    parser.add_argument(
        "--target",
        "-t",
        type=Path,
        default=Path("."),
        help="Target directory to scan (default: current working directory).",
    )
    parser.add_argument(
        "--blocklist-file",
        "-b",
        type=Path,
        default=None,
        help="Path to an external newline-delimited file of forbidden keywords (# comments ignored).",
    )
    parser.add_argument(
        "--blocklist",
        action="append",
        default=[],
        help="Additional blocklist keyword (repeatable).",
    )
    parser.add_argument(
        "--substring-blocklist",
        action="store_true",
        help="Match blocklist keywords as substrings instead of identifier boundaries.",
    )
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        help="Glob pattern of relative paths or filenames to exclude (repeatable).",
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Disable inline '# leak-guard: ignore' suppressions.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint. Returns 0 on pass, 1 on findings, 2 on configuration error."""
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    keywords: list[str] = list(args.blocklist)
    if args.blocklist_file is not None:
        try:
            keywords.extend(load_blocklist_file(args.blocklist_file))
        except OSError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

    config = ScanConfig(
        target_dir=args.target,
        blocklist_keywords=tuple(keywords),
        substring_blocklist=args.substring_blocklist,
        exclude_globs=tuple(args.exclude),
        strict=args.strict,
    )

    try:
        result = scan_repository(config)
    except OSError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    output = (
        format_json_report(result)
        if args.format == "json"
        else format_text_report(result)
    )
    print(output)
    return 0 if result.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
