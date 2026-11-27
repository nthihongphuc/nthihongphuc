# Nguyễn Thị Hồng Phúc (`@nthihongphuc`)

### Database Administrator | DataOps & Data Platform | SQL Server • PostgreSQL • Oracle • ClickHouse

Mid-level Database Administrator & DataOps / Data Platform Engineer focused on **reliable database migrations**, **high-availability & PITR resilience**, **real-time CDC & analytical pipelines**, **zero-downtime schema CI/CD**, and **proactive multi-engine observability** across Microsoft SQL Server, PostgreSQL, Oracle Database, and ClickHouse.

---

## Core Engineering Domains

- **Migration Engineering** — Dependency-aware SQL Server wave planning (`dbatools`), heterogeneous SQL Server → PostgreSQL immutable-snapshot parity auditing, and gated cutover automation.
- **High Availability, Backup & Observability (DBRE)** — PostgreSQL Streaming Replication & failover drills, PgBouncer transaction pooling, `pgBackRest` & Oracle RMAN point-in-time recovery (PITR), and Prometheus/Grafana/Alertmanager SRE stacks.
- **DataOps & Zero-Downtime CI/CD** — Liquibase multi-environment delivery, `sqlglot` zero-downtime DDL linting in GitHub Actions, YAML Data Contracts, and automated OLTP↔OLAP reconciliation.
- **Real-Time Data Platform & Analytics** — PostgreSQL WAL logical replication → Debezium → Redpanda → ClickHouse (`ReplacingMergeTree`) streaming ingestion with containerized `dbt-clickhouse` staging/mart transformations.
- **Database Security & Automation** — Least-privilege RBAC, Oracle VPD (`SYS_CONTEXT`) & Unified Auditing, Apache Airflow operational automation, and automated pre-push secret/leak scanning.

---

## Portfolio Architecture Overview

```mermaid
flowchart LR
    subgraph Migration ["Migration & Cutover"]
        A["Wave Planning & dbatools (mssql-wave-migration-kit)"]
        B["Immutable Parity & Audit (mssql-to-pg-parity-kit)"]
    end
    subgraph DBRE ["Core DBA & DBRE Operations"]
        C["Airflow Health & Maintenance (db-ops-automation-airflow)"]
        D["PG HA, PgBouncer, PITR & Prom/Grafana (pg-ha-pitr-observability-lab)"]
        E["Oracle 23ai Security, Tuning & RMAN (oracle-dba-security-tuning-lab)"]
    end
    subgraph DataPlatform ["DataOps & Real-Time Platform"]
        F["Liquibase CI/CD + Debezium CDC -> ClickHouse + dbt (dataops-cdc-platform-blueprint)"]
    end
    G["Pre-Push Security Guard (pre_push_leak_guard.py)"] -. "Blocks secrets, private IPs & disallowed files" .-> Migration
    G -.-> DBRE
    G -.-> DataPlatform
    Migration --> DBRE --> DataPlatform
```

---

## Tech Stack

| Layer | Technologies & Capabilities |
| :--- | :--- |
| **Primary RDBMS** | **Microsoft SQL Server** (T-SQL, DMVs, Query Store, Always On / Backup & Restore, `dbatools`) • **PostgreSQL 16** (PL/pgSQL, Streaming & Logical Replication, PgBouncer, `pgBackRest` PITR, Autovacuum/Bloat & MVCC tuning) |
| **Expanding RDBMS & OLAP** | **Oracle Database 19c / 23ai** (CDB/PDB, RBAC, `DBMS_ASSERT`, VPD, Unified Auditing, `DBMS_XPLAN`, RMAN) • **ClickHouse** (`ReplacingMergeTree`, Kafka Engine, Materialized Views, real-time analytics) |
| **DataOps & Streaming** | **Debezium** (PostgreSQL `pgoutput` CDC) • **Redpanda / Kafka** • **`dbt-core` & `dbt-clickhouse`** • **Liquibase** • **Zero-Downtime DDL Linting** • **YAML Data Contracts** |
| **Automation, Monitoring & CI/CD** | **Python 3.10+** (`pytest`, `sqlglot`, CLI tooling) • **PowerShell & `dbatools`** • **Apache Airflow** • **Prometheus, `postgres_exporter`, Grafana, Alertmanager** • **Docker Compose & GitHub Actions** |

---

## Featured Portfolio Projects (6 Flagship Repositories)

| # | Repository | Role Focus | Highlights (Live-Verified) |
| :---: | :--- | :--- | :--- |
| 1 | [**`mssql-to-pg-parity-kit`**](https://github.com/nthihongphuc/mssql-to-pg-parity-kit) | DBA • Migration • DataOps | Immutable-snapshot SQL Server → PostgreSQL parity engine with canonical-token matching, 13 `sqlglot`-verified read-only catalog queries, 5-layer comparators (Naming, Structure, Exact-Decimal Data, Routines, Security), and a PostgreSQL `migration_audit` ledger. |
| 2 | [**`mssql-wave-migration-kit`**](https://github.com/nthihongphuc/mssql-wave-migration-kit) | SQL Server DBA • DBRE | Read-only DMV collector → cross-DB dependency graph & Tarjan SCC cycle detection → human-approved `waves.yml` gate → PowerShell AST-verified `dbatools` 2.x cutover generator (tail-log `NORECOVERY`, `-Continue`, Agent prerequisites, `DBCC CHECKDB`). |
| 3 | [**`db-ops-automation-airflow`**](https://github.com/nthihongphuc/db-ops-automation-airflow) | DBA • DataOps | Apache Airflow DAGs & decoupled Python evaluators for SQL Server (blocking chains, `RESOURCE_SEMAPHORE` memory grants, `ONLINE = ON (WAIT_AT_LOW_PRIORITY)` index maintenance) and PostgreSQL (cache/XID/standby-safe lag health, vacuum & invalid-index advisor). |
| 4 | [**`pg-ha-pitr-observability-lab`**](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab) | Mid–Senior DBA • DBRE | Containerized PostgreSQL 16 Primary/Standby HA lab with PgBouncer (120c > `max_connections=100` at 0% error), `pgBackRest` PITR drill (RTO `6.82s` / RPO `0`), Failover drill (Timeline `1→2`, RTO `1.47s`), and Prometheus + Alertmanager + 10-panel Grafana SRE stack. |
| 5 | [**`dataops-cdc-platform-blueprint`**](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint) | DataOps • Data Platform | End-to-end Zero-Downtime Liquibase CI/CD (`sqlglot` linter `ZD001–ZD006` + GitHub Actions), live sub-second CDC (`PG16 → Debezium → Redpanda → ClickHouse ReplacingMergeTree`), containerized `dbt-clickhouse` (`42/42` models & tests + `4/4` freshness), and live OLTP↔OLAP YAML Data Contracts. |
| 6 | [**`oracle-dba-security-tuning-lab`**](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab) | Oracle DBA | Containerized Oracle 23ai PDB lab featuring `DBMS_ASSERT` privilege delegation, Shared-Pool-friendly VPD (`SYS_CONTEXT`), Unified Auditing + rolling watermark purge, lock-ordered OLTP concurrency & `DBMS_XPLAN` tuning, and RMAN PITR DR runbooks. |

---

## Engineering Principles

1. **Read-Only First** — Always inspect metadata, dependencies, execution plans, and lock graphs via non-intrusive read-only queries before modifying any database state.
2. **Idempotent Automation** — Every migration wave, Airflow task, and maintenance script is built to be safely re-runnable and protected by explicit pre-flight gates.
3. **Evidence-Based Tuning** — Diagnose with wait statistics, logical reads, bloat ratios, and execution plans before and after every change—no guesswork tuning.
4. **Least Privilege & Secret Hygiene** — Enforce scoped service roles, row-level policies/auditing where required, and automated pre-push secret/IP/file leak checks.

---

## Included Tooling: Pre-Push Security & Leak Guard

This profile repository also includes a zero-dependency Python 3.10+ security scanner ([`scripts/pre_push_leak_guard.py`](scripts/pre_push_leak_guard.py)) used across all portfolio repositories before pushing to GitHub.

It blocks pushes (exit code `1`) if it detects:
- **Forbidden sensitive files**: `.env`, `.env.*` (excluding `.env.example`), `*.bak`, `*.backup`, `*.trn`, `*.dmp`, `*.kdbx`, `*.log`, `*.token`, `id_rsa`, `*.pem`, `*.key`, `*.p12`, `.pgpass`, `tnsnames.ora`, etc.
- **Hardcoded credentials & tokens**: Database URIs or ADO/ODBC strings with real passwords, API keys/tokens (AWS, GitHub, Slack, Cloudinary), private key blocks, and non-placeholder credential assignments (with secret masking in reports).
- **Private RFC 1918 IPv4 addresses**: `10.x.x.x`, `172.16–31.x.x`, and `192.168.x.x` (while allowing `127.0.0.1` and RFC 5737 documentation ranges).
- **External custom blocklists**: Confidential keywords loaded at runtime via `--blocklist-file` or `--blocklist` (never hardcoded in the public repository).

### Quickstart

```bash
# Scan a repository directory before pushing
python scripts/pre_push_leak_guard.py --target /path/to/repo

# Scan with a local-only (untracked) custom blocklist file and JSON output for CI
python scripts/pre_push_leak_guard.py \
  --target /path/to/repo \
  --blocklist-file ~/local-blocklist.txt \
  --format json

# Run unit test suite
python -m pytest -v
```

### Sample Output

```text
Pre-Push Leak Guard Report | Target: /path/to/repo
Files scanned: 24 | Findings: 0
STATUS: PASS (0 security or hygiene issues detected)
```

---

## Contact & Links

- **GitHub**: [github.com/nthihongphuc](https://github.com/nthihongphuc)
- **LinkedIn**: [linkedin.com/in/nthphuc](https://www.linkedin.com/in/nthphuc/)
- **Email**: [nthphuc0503@gmail.com](mailto:nthphuc0503@gmail.com)
