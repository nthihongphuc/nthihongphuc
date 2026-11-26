# Nguyễn Thị Hồng Phúc (`@nthihongphuc`)

### Database Administrator | SQL Server • PostgreSQL • Oracle

Mid-level Database Administrator focused on **reliable database migrations**, **proactive performance tuning**, **high-availability operations**, **database security**, and **idempotent DBA automation** across Microsoft SQL Server, PostgreSQL, and Oracle Database environments.

---

## Core DBA Domains

- **Migration Engineering** — Dependency-aware wave planning, heterogeneous SQL Server → PostgreSQL schema/data parity auditing, and gated cutover automation.
- **Proactive Monitoring & Performance Tuning** — Wait-statistics & Query Store analysis, buffer pool / memory sizing, index hygiene, PostgreSQL MVCC/autovacuum tuning, and Oracle OLTP concurrency optimization.
- **High Availability, Backup & Recovery** — RPO/RTO-driven backup verification, point-in-time recovery (PITR), SQL Server AG/Log Shipping operations, and Oracle RMAN disaster recovery drills.
- **Database Security & Compliance** — Least-privilege RBAC, Oracle VPD & Unified Auditing, credential hygiene, and automated pre-push secret/leak scanning.
- **DBA Automation & Platform Ops** — Reproducible operational tooling built with Python, PowerShell (`dbatools`), Apache Airflow, Docker, and Git/CI-CD.

---

## Portfolio Architecture Overview

```mermaid
flowchart LR
    A["Discovery & Wave Planning (mssql-wave-migration-kit)"] --> B["Heterogeneous Parity & Audit (mssql-to-pg-parity-kit)"]
    B --> C["Automated Health & Maintenance (db-ops-automation-airflow)"]
    C --> D["Security, Tuning & RMAN DR (oracle-dba-security-tuning-lab)"]
    G["Pre-Push Security Guard (pre_push_leak_guard.py)"] -. "Blocks secrets, private IPs & disallowed files" .-> A
    G -.-> B
    G -.-> C
    G -.-> D
```

---

## Tech Stack

| Layer | Technologies & Capabilities |
| :--- | :--- |
| **Primary RDBMS** | **Microsoft SQL Server** (T-SQL, DMVs, Query Store, Always On / Backup & Restore, Extended Events, `dbatools`) • **PostgreSQL** (PL/pgSQL, `pg_stat_*`, Autovacuum/Bloat & MVCC tuning, Logical Replication, `pg_dump`/`pg_basebackup`) |
| **Expanding RDBMS** | **Oracle Database 19c / 23ai** (CDB/PDB architecture, RBAC, Virtual Private Database, Unified Auditing, Execution Plans & Bind Variables, RMAN Backup & Recovery) |
| **Automation & Orchestration** | **Python 3.10+** (`pytest`, CLI tooling, metadata/parity engines) • **PowerShell & `dbatools`** • **Apache Airflow** (scheduled DB health & maintenance DAGs) |
| **Infrastructure & Delivery** | **Docker & Docker Compose** (reproducible multi-engine labs) • **Git / GitHub Actions CI** • **Pre-push Security Scanning** |

---

## Featured Portfolio Projects

| Repository | Focus Area | Highlights |
| :--- | :--- | :--- |
| [**`mssql-to-pg-parity-kit`**](https://github.com/nthihongphuc/mssql-to-pg-parity-kit) | Heterogeneous Migration Validation | Immutable-snapshot SQL Server → PostgreSQL parity framework with canonical-token matching, 13 `sqlglot`-verified read-only catalog queries, 5-layer comparators (Naming, Structure, Exact-Decimal Data, Routines, Security), and a PostgreSQL `migration_audit` ledger. |
| [**`mssql-wave-migration-kit`**](https://github.com/nthihongphuc/mssql-wave-migration-kit) | Dependency-Aware Wave Migration | Read-only DMV collector → cross-DB dependency graph & Tarjan SCC cycle detection → human-approved `waves.yml` gate → PowerShell AST-verified `dbatools` 2.x cutover generator (tail-log `NORECOVERY`, `-Continue`, Agent prerequisites, `DBCC CHECKDB`). |
| [**`db-ops-automation-airflow`**](https://github.com/nthihongphuc/db-ops-automation-airflow) | Automated Multi-Engine DB Ops | Apache Airflow DAGs & decoupled Python evaluators for SQL Server (blocking chains, `RESOURCE_SEMAPHORE` memory grants, `ONLINE = ON (WAIT_AT_LOW_PRIORITY)` index maintenance) and PostgreSQL (cache/XID/standby-safe lag health, vacuum & invalid-index advisor). |
| [**`oracle-dba-security-tuning-lab`**](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab) | Oracle 23ai Security, Tuning & DR | Containerized Oracle 23ai PDB lab featuring `DBMS_ASSERT` privilege delegation, Shared-Pool-friendly VPD (`SYS_CONTEXT`), Unified Auditing + rolling watermark purge, lock-ordered OLTP concurrency & `DBMS_XPLAN` tuning, and RMAN PITR DR runbooks. |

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
