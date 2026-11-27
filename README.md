<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg" />
    <img alt="Nguyễn Thị Hồng Phúc — Database Administrator · DataOps & Data Platform Engineer" src="assets/hero-dark.svg" width="100%" />
  </picture>
</div>

<p align="center">
  <a href="https://www.linkedin.com/in/nthphuc/"><img src="https://img.shields.io/badge/LinkedIn-nthphuc-0A66C2?style=for-the-badge" alt="LinkedIn" height="28" /></a>
  <a href="mailto:nthphuc0503@gmail.com"><img src="https://img.shields.io/badge/Email-nthphuc0503%40gmail.com-0284C7?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" height="28" /></a>
  <a href="https://github.com/nthihongphuc/nthihongphuc/actions/workflows/ci.yml"><img src="https://github.com/nthihongphuc/nthihongphuc/actions/workflows/ci.yml/badge.svg" alt="Profile CI Status" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge" alt="MIT License" height="28" /></a>
</p>

<p align="center">
  <strong>Database Administrator &amp; DataOps / Data Platform Engineer</strong> specializing in <strong>zero-downtime migrations</strong>, <strong>high-availability &amp; PITR resilience</strong>, <strong>sub-second CDC analytics pipelines</strong>, and <strong>multi-engine observability</strong> across SQL Server, PostgreSQL 16, Oracle 23ai, and ClickHouse.
</p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/metrics-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/metrics-light.svg" />
    <img alt="Live-Verified Metrics: 6.82s RTO & 0 RPO, 443ms CDC & 42/42 dbt, 1,666 TPS @ 120c, 247 Tests & 0 Leaks" src="assets/metrics-dark.svg" width="100%" />
  </picture>
</div>

---

## Featured Portfolio (6 Live-Verified Flagship Repositories)

| Repository | Domain Focus | Live-Verified Engineering Highlights | CI |
| :--- | :--- | :--- | :---: |
| [**`mssql-to-pg-parity-kit`**](https://github.com/nthihongphuc/mssql-to-pg-parity-kit) | `Migration · DataOps` | Immutable-snapshot SQL Server → PostgreSQL parity engine with canonical-token matching, 13 `sqlglot`-verified read-only queries, 5-layer comparators (Naming, Structure, Exact-Decimal Data, Routines, Security), and a PG `migration_audit` ledger. | [![CI](https://github.com/nthihongphuc/mssql-to-pg-parity-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/mssql-to-pg-parity-kit/actions/workflows/ci.yml) |
| [**`mssql-wave-migration-kit`**](https://github.com/nthihongphuc/mssql-wave-migration-kit) | `SQL Server · DBRE` | Read-only DMV collector → cross-DB dependency graph & Tarjan SCC cycle detection → human-approved `waves.yml` gate → PowerShell AST-verified `dbatools` 2.x cutover generator (tail-log `NORECOVERY`, `-Continue`, `DBCC CHECKDB`). | [![CI](https://github.com/nthihongphuc/mssql-wave-migration-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/mssql-wave-migration-kit/actions/workflows/ci.yml) |
| [**`db-ops-automation-airflow`**](https://github.com/nthihongphuc/db-ops-automation-airflow) | `DBA · Automation` | Apache Airflow DAGs & decoupled Python evaluators for SQL Server (blocking chains, `RESOURCE_SEMAPHORE`, `ONLINE = ON (WAIT_AT_LOW_PRIORITY)` index maintenance) and PostgreSQL (XID/cache/standby-safe lag & vacuum advisor). | [![CI](https://github.com/nthihongphuc/db-ops-automation-airflow/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/db-ops-automation-airflow/actions/workflows/ci.yml) |
| [**`pg-ha-pitr-observability-lab`**](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab) | `PG16 HA · PITR · SRE` | Containerized PostgreSQL 16 Primary/Standby HA with PgBouncer (`1,666 TPS @ 120c > max_connections=100`, `0%` errors), `pgBackRest` PITR (`6.82s` RTO / `0` RPO), Failover (`1.47s` RTO, TL `1→2`), and Prometheus + Alertmanager + 10-panel Grafana stack. | [![CI](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab/actions/workflows/ci.yml) |
| [**`dataops-cdc-platform-blueprint`**](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint) | `DataOps · CDC · dbt` | Zero-downtime Liquibase CI/CD (`sqlglot` linter `ZD001–ZD006`), live `443ms` CDC (`PG16 → Debezium → Redpanda → ClickHouse ReplacingMergeTree`), containerized `dbt-clickhouse` (`42/42` models/tests + `4/4` freshness), and live OLTP↔OLAP YAML Data Contracts. | [![CI](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint/actions/workflows/dataops-ci.yml/badge.svg)](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint/actions/workflows/dataops-ci.yml) |
| [**`oracle-dba-security-tuning-lab`**](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab) | `Oracle 23ai · Security` | Containerized Oracle 23ai PDB lab featuring `DBMS_ASSERT` privilege delegation, Shared-Pool-friendly VPD (`SYS_CONTEXT`), Unified Auditing + rolling watermark purge, lock-ordered OLTP concurrency & `DBMS_XPLAN` tuning, and RMAN PITR DR runbooks. | [![CI](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab/actions/workflows/ci.yml) |

---

## Portfolio Architecture Ecosystem

```mermaid
flowchart LR
    subgraph Migration ["1. Migration & Cutover"]
        A["mssql-wave-migration-kit (DMV Graph · Tarjan SCC · dbatools)"]
        B["mssql-to-pg-parity-kit (Immutable Snapshots · 5-Layer Parity)"]
    end

    subgraph DBRE ["2. Core DBA, HA & Security"]
        C["pg-ha-pitr-observability-lab (PG16 HA · PgBouncer · pgBackRest · Grafana)"]
        D["oracle-dba-security-tuning-lab (Oracle 23ai · VPD · Unified Audit · RMAN)"]
        E["db-ops-automation-airflow (Airflow DAGs · Health & Index Evaluators)"]
    end

    subgraph DataPlatform ["3. DataOps & Real-Time Platform"]
        F["dataops-cdc-platform-blueprint (Liquibase CI/CD · Debezium · Redpanda · ClickHouse · dbt)"]
    end

    G["Pre-Push Security Guard (scripts/pre_push_leak_guard.py)"]

    Migration --> DBRE --> DataPlatform
    G -. "Blocks secrets, private IPs & sensitive files" .-> Migration
    G -.-> DBRE
    G -.-> DataPlatform
```

---

## Tech Stack

| Layer | Technologies & Capabilities |
| :--- | :--- |
| **RDBMS & OLAP** | ![SQL Server](https://img.shields.io/badge/SQL_Server-CC2927?style=flat-square) ![PostgreSQL 16](https://img.shields.io/badge/PostgreSQL_16-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Oracle 23ai](https://img.shields.io/badge/Oracle_23ai-F80000?style=flat-square) ![ClickHouse](https://img.shields.io/badge/ClickHouse-FFCC01?style=flat-square&logo=clickhouse&logoColor=111111) |
| **DataOps & Streaming** | ![Debezium CDC](https://img.shields.io/badge/Debezium_CDC-0EA5E9?style=flat-square) ![Redpanda / Kafka](https://img.shields.io/badge/Redpanda_%2F_Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white) ![dbt-clickhouse](https://img.shields.io/badge/dbt--clickhouse-FF694B?style=flat-square&logo=dbt&logoColor=white) ![Liquibase](https://img.shields.io/badge/Liquibase-2962FF?style=flat-square) ![sqlglot DDL Lint](https://img.shields.io/badge/sqlglot_DDL_Lint-6366F1?style=flat-square) ![YAML Data Contracts](https://img.shields.io/badge/YAML_Data_Contracts-475569?style=flat-square) |
| **HA · Backup · Observability** | ![PgBouncer](https://img.shields.io/badge/PgBouncer-336791?style=flat-square) ![pgBackRest PITR](https://img.shields.io/badge/pgBackRest_PITR-0284C7?style=flat-square) ![Oracle RMAN](https://img.shields.io/badge/Oracle_RMAN-B91C1C?style=flat-square) ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white) ![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white) ![Alertmanager](https://img.shields.io/badge/Alertmanager-D97706?style=flat-square) |
| **Automation & Delivery** | ![Python 3.12](https://img.shields.io/badge/Python_3.12-3776AB?style=flat-square&logo=python&logoColor=white) ![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white) ![Apache Airflow](https://img.shields.io/badge/Apache_Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white) ![PowerShell & dbatools](https://img.shields.io/badge/PowerShell_%26_dbatools-5391FE?style=flat-square) ![Docker Compose](https://img.shields.io/badge/Docker_Compose-2496ED?style=flat-square&logo=docker&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) |

---

<details>
<summary><strong>Core Engineering Principles</strong> — Read-Only First · Idempotent Automation · Evidence-Based Tuning · Zero-Leak Hygiene</summary>

1. **Read-Only First** — Inspect catalog metadata, dependency graphs, wait events, execution plans, and lock chains via non-intrusive read-only queries before mutating any database state.
2. **Idempotent Automation** — Design every migration wave, Airflow DAG task, backup drill, and schema deployment to be safely re-runnable and protected by explicit pre-flight gates.
3. **Evidence-Based Tuning** — Diagnose bottlenecks with concrete before/after telemetry—wait statistics, buffer hits, logical reads, bloat ratios, `DBMS_XPLAN` / `EXPLAIN (ANALYZE, BUFFERS)`, and live failover timings—never guesswork.
4. **Least Privilege & Zero-Leak Hygiene** — Enforce scoped service roles, row-level VPD & Unified Auditing where required, and automated strict pre-push secret, private-IP, and sensitive-file checks across every repository.

</details>

<details>
<summary><strong>Included Tooling: Pre-Push Security &amp; Leak Guard</strong> (<code>scripts/pre_push_leak_guard.py</code>)</summary>

This profile repository ships a zero-dependency Python 3.10+ security scanner ([`scripts/pre_push_leak_guard.py`](scripts/pre_push_leak_guard.py)) enforced across all portfolio repositories before every push and in CI.

**Blocking Checks (exit code `1` on findings):**
- **Forbidden sensitive files**: `.env`, `.env.*` (excluding `.env.example`), `*.bak`, `*.backup`, `*.trn`, `*.dmp`, `*.kdbx`, `*.log`, `*.token`, `id_rsa`, `*.pem`, `*.key`, `*.p12`, `.pgpass`, `tnsnames.ora`, etc.
- **Hardcoded credentials & tokens**: Database URIs and ADO/ODBC strings with real passwords, cloud/VCS tokens (AWS, GitHub, Slack, Cloudinary), private key blocks, and non-placeholder credential assignments (masked in output logs).
- **Private RFC 1918 IPv4 addresses**: `10.x.x.x`, `172.16–31.x.x`, and `192.168.x.x` (while permitting `127.0.0.1` and RFC 5737 documentation ranges).
- **External custom blocklists**: Confidential keywords loaded strictly at runtime via `--blocklist-file` or `--blocklist` (never committed to public Git).

**Quickstart:**

```bash
# Strict scan of a repository before pushing
python scripts/pre_push_leak_guard.py --target . --strict

# Scan with a local-only (untracked) custom blocklist and JSON output for CI
python scripts/pre_push_leak_guard.py \
  --target /path/to/repo \
  --blocklist-file ~/local-blocklist.txt \
  --format json

# Run unit test suite
python -m pytest -v
```

**Sample Output:**

```text
Pre-Push Leak Guard Report | Target: /path/to/repo
Files scanned: 12 | Findings: 0
STATUS: PASS (0 security or hygiene issues detected)
```

</details>

---

<p align="center">
  <sub>
    Built clean-room &amp; live-verified by <strong>Nguyễn Thị Hồng Phúc</strong> (<code>@nthihongphuc</code>) ·
    <a href="https://github.com/nthihongphuc">GitHub</a> ·
    <a href="https://www.linkedin.com/in/nthphuc/">LinkedIn</a> ·
    <a href="mailto:nthphuc0503@gmail.com">Email</a> ·
    <a href="LICENSE">MIT License</a>
  </sub>
</p>
