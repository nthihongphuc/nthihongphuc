### Hi, I'm Phúc (`@nthihongphuc`)

Database Administrator based in Ho Chi Minh City, Vietnam — working day-to-day with **SQL Server** and **PostgreSQL**, expanding into **Oracle**, and building **DataOps / ClickHouse** pipelines.

Most of my production work lives in private company repositories. This profile is where I keep clean-room labs, migration tooling, and operational scripts built around problems I actually run into: safe cutovers, replication & recovery drills, zero-downtime schema changes, and keeping OLTP systems predictable under load.

---

### Projects

#### High Availability, Recovery & Operations
- **[pg-ha-pitr-observability-lab](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab)** — Reproducible PostgreSQL 16 Primary/Standby lab with PgBouncer transaction pooling, `pgBackRest` full/incremental PITR and failover drills, plus Prometheus, Alertmanager, and Grafana dashboards.  
  `PostgreSQL 16` · `PgBouncer` · `pgBackRest` · `Prometheus` · `Grafana` · `Docker`
- **[db-ops-automation-airflow](https://github.com/nthihongphuc/db-ops-automation-airflow)** — Apache Airflow DAGs and standalone Python evaluators for SQL Server instance health, memory grant pressure, online index maintenance (`WAIT_AT_LOW_PRIORITY`), and PostgreSQL vacuum & invalid-index advisories.  
  `Apache Airflow` · `SQL Server` · `PostgreSQL` · `Python`
- **[oracle-dba-security-tuning-lab](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab)** — Containerized Oracle 23ai Free PDB lab covering least-privilege RBAC (`DBMS_ASSERT`), VPD cursor sharing (`SYS_CONTEXT`), Unified Auditing with rolling purge jobs, OLTP lock-ordering & `DBMS_XPLAN` tuning, and RMAN PITR runbooks.  
  `Oracle 23ai` · `PL/SQL` · `VPD` · `RMAN` · `Docker`

#### Migrations, DataOps & Real-Time CDC
- **[dataops-cdc-platform-blueprint](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint)** — End-to-end DataOps pipeline combining Liquibase migrations, a `sqlglot` zero-downtime DDL linter, real-time CDC from PostgreSQL via Debezium & Redpanda into ClickHouse (`ReplacingMergeTree`), `dbt-clickhouse` models, and YAML data contracts.  
  `PostgreSQL 16` · `Debezium` · `Redpanda` · `ClickHouse` · `dbt` · `Liquibase`
- **[mssql-to-pg-parity-kit](https://github.com/nthihongphuc/mssql-to-pg-parity-kit)** — Offline migration verification kit using frozen read-only snapshots to compare SQL Server and PostgreSQL across naming, structure, data aggregates, routines, and grants, logging results to a PostgreSQL audit schema.  
  `SQL Server` · `PostgreSQL` · `Python` · `sqlglot`
- **[mssql-wave-migration-kit](https://github.com/nthihongphuc/mssql-wave-migration-kit)** — Read-only SQL Server DMV collector that maps cross-database dependencies, proposes DBA-approved migration waves, and generates syntax-checked `dbatools` PowerShell cutover scripts.  
  `SQL Server` · `PowerShell` · `dbatools` · `Python`

---

### Day-to-Day Stack

- **Databases**: SQL Server (DMVs, Query Store, Always On, `dbatools`), PostgreSQL 16 (Streaming & Logical Replication, PgBouncer, `pgBackRest`), Oracle 19c/23ai (PDB, VPD, RMAN), ClickHouse
- **DataOps & Streaming**: Liquibase, `sqlglot`, Debezium, Redpanda/Kafka, `dbt-clickhouse`, YAML Data Contracts
- **Automation & Monitoring**: Python (`pytest`), PowerShell, Bash, Apache Airflow, Prometheus, Grafana, Alertmanager, Docker Compose, GitHub Actions

---

### Notes & Utilities

This profile repository also holds [`scripts/pre_push_leak_guard.py`](scripts/pre_push_leak_guard.py), a zero-dependency Python scanner I run locally and in CI before publishing repos to catch accidental `.env` files, database dumps, hardcoded credentials, or RFC 1918 IPs.

<details>
<summary>CI status across repositories &amp; leak-guard usage</summary>

<br/>

| Repository | Workflow |
| :--- | :--- |
| [pg-ha-pitr-observability-lab](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab) | [![CI](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab/actions/workflows/ci.yml) |
| [dataops-cdc-platform-blueprint](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint) | [![CI](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint/actions/workflows/dataops-ci.yml/badge.svg)](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint/actions/workflows/dataops-ci.yml) |
| [mssql-to-pg-parity-kit](https://github.com/nthihongphuc/mssql-to-pg-parity-kit) | [![CI](https://github.com/nthihongphuc/mssql-to-pg-parity-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/mssql-to-pg-parity-kit/actions/workflows/ci.yml) |
| [mssql-wave-migration-kit](https://github.com/nthihongphuc/mssql-wave-migration-kit) | [![CI](https://github.com/nthihongphuc/mssql-wave-migration-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/mssql-wave-migration-kit/actions/workflows/ci.yml) |
| [db-ops-automation-airflow](https://github.com/nthihongphuc/db-ops-automation-airflow) | [![CI](https://github.com/nthihongphuc/db-ops-automation-airflow/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/db-ops-automation-airflow/actions/workflows/ci.yml) |
| [oracle-dba-security-tuning-lab](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab) | [![CI](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab/actions/workflows/ci.yml) |
| [nthihongphuc](https://github.com/nthihongphuc/nthihongphuc) | [![CI](https://github.com/nthihongphuc/nthihongphuc/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/nthihongphuc/actions/workflows/ci.yml) |

```bash
python scripts/pre_push_leak_guard.py --target . --strict
python -m pytest -v
```

</details>

---

Reach me on [LinkedIn](https://www.linkedin.com/in/nthphuc/) or via email at [nthphuc0503@gmail.com](mailto:nthphuc0503@gmail.com).
