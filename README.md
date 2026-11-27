<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/console-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/console-light.svg" />
  <img alt="Nguyễn Thị Hồng Phúc — Database Administrator · DataOps & Data Platform" src="assets/console-dark.svg" width="880" />
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/nthphuc/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:nthphuc0503@gmail.com">nthphuc0503@gmail.com</a> &nbsp;·&nbsp;
  <a href="#featured-engineering-work">6 Flagship Repositories</a> &nbsp;·&nbsp;
  <a href="https://github.com/nthihongphuc/nthihongphuc/actions/workflows/ci.yml">CI Passing</a> &nbsp;·&nbsp;
  <a href="LICENSE">MIT License</a>
</p>

> I design, operate, and automate stateful data systems—focusing on **production reliability, zero-downtime schema evolution, high-availability failover & PITR, and real-time OLTP-to-OLAP pipelines** across SQL Server, PostgreSQL, Oracle, and ClickHouse.

---

### Featured Engineering Work

Each repository below is built clean-room, verified end-to-end on real containerized engines, and gated by automated CI.

| Repository | Operational Guarantee & Verified Result | CI |
| :--- | :--- | :---: |
| [**`pg-ha-pitr-observability-lab`**](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab)<br/><sub>PostgreSQL 16 · PgBouncer · pgBackRest · Prometheus · Grafana</sub> | Primary/Standby streaming HA (`0` lag), `1,666 TPS` @ 120 clients (`0%` errors), `pgBackRest` PITR (`6.82s` RTO / `0` RPO), failover (`1.47s` RTO, TL `1→2`), 10/10 Grafana panels live. | [![CI](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab/actions/workflows/ci.yml) |
| [**`dataops-cdc-platform-blueprint`**](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint)<br/><sub>Liquibase · Debezium · Redpanda · ClickHouse · dbt</sub> | Zero-downtime DDL linter (`ZD001–ZD006`), `443ms` live CDC (`INSERT`/`UPDATE`/`DELETE` + LSN ordering), `42/42` `dbt-clickhouse` checks + `4/4` freshness, live OLTP↔OLAP YAML contracts. | [![CI](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint/actions/workflows/dataops-ci.yml/badge.svg)](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint/actions/workflows/dataops-ci.yml) |
| [**`mssql-to-pg-parity-kit`**](https://github.com/nthihongphuc/mssql-to-pg-parity-kit)<br/><sub>SQL Server · PostgreSQL · Python · sqlglot</sub> | Immutable-snapshot heterogeneous migration parity across 5 layers (Naming, Structure, Exact-Decimal Data, Routines, Security), 13 read-only catalog queries, and PostgreSQL audit ledger. | [![CI](https://github.com/nthihongphuc/mssql-to-pg-parity-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/mssql-to-pg-parity-kit/actions/workflows/ci.yml) |
| [**`mssql-wave-migration-kit`**](https://github.com/nthihongphuc/mssql-wave-migration-kit)<br/><sub>SQL Server · PowerShell · dbatools 2.x · Python</sub> | Read-only DMV collector, cross-DB dependency graph & Tarjan SCC cycle detection, human-approved `waves.yml` gate, and AST-verified `dbatools` tail-log cutover scripts. | [![CI](https://github.com/nthihongphuc/mssql-wave-migration-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/mssql-wave-migration-kit/actions/workflows/ci.yml) |
| [**`db-ops-automation-airflow`**](https://github.com/nthihongphuc/db-ops-automation-airflow)<br/><sub>Apache Airflow · SQL Server · PostgreSQL · Python</sub> | Automated health checks, `RESOURCE_SEMAPHORE` memory grant reports, `ONLINE = ON (WAIT_AT_LOW_PRIORITY)` index maintenance, and PostgreSQL vacuum / invalid-index advisor. | [![CI](https://github.com/nthihongphuc/db-ops-automation-airflow/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/db-ops-automation-airflow/actions/workflows/ci.yml) |
| [**`oracle-dba-security-tuning-lab`**](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab)<br/><sub>Oracle 23ai Free · PL/SQL · VPD · Unified Audit · RMAN</sub> | Hardened PDB RBAC (`DBMS_ASSERT`), Shared-Pool-friendly VPD (`SYS_CONTEXT`), rolling Unified Audit purge, lock-ordered OLTP concurrency & `DBMS_XPLAN` benchmarks, and RMAN PITR runbook. | [![CI](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab/actions/workflows/ci.yml) |

---

### Technical Stack

| Layer | Core Capabilities |
| :--- | :--- |
| **OLTP & Relational** | Microsoft SQL Server (DMVs, Query Store, Always On, `dbatools`) · PostgreSQL 16 (Streaming & Logical Replication, PgBouncer, MVCC/Autovacuum) · Oracle 19c / 23ai (CDB/PDB, VPD, Unified Auditing, RMAN) |
| **OLAP & Streaming** | ClickHouse (`ReplacingMergeTree`, Kafka Engine, Materialized Views) · Debezium (`pgoutput` CDC) · Redpanda / Kafka · `dbt-core` & `dbt-clickhouse` |
| **DataOps & Governance** | Liquibase Multi-Env CI/CD · `sqlglot` Zero-Downtime DDL Linting · YAML Data Contracts · OLTP↔OLAP Reconciliation · Pre-Push Secret/IP Guard |
| **Reliability & Automation** | `pgBackRest` PITR · Prometheus, `postgres_exporter`, Grafana, Alertmanager · Apache Airflow · Python 3.12 (`pytest`) · PowerShell · Docker Compose · GitHub Actions |

---

### Portfolio Architecture

```mermaid
flowchart TB
    subgraph S1 ["1. Migration & Schema Governance"]
        direction LR
        M1["mssql-wave-migration-kit\nDMV Graph · Waves · dbatools"]
        M2["mssql-to-pg-parity-kit\nImmutable Snapshots · 5-Layer Audit"]
    end

    subgraph S2 ["2. Production DBA, HA & Security"]
        direction LR
        D1["pg-ha-pitr-observability-lab\nPG16 HA · PgBouncer · pgBackRest · Grafana"]
        D2["db-ops-automation-airflow\nMSSQL & PG Health · Index/Vacuum Ops"]
        D3["oracle-dba-security-tuning-lab\nOracle 23ai · VPD · Audit · RMAN"]
    end

    subgraph S3 ["3. DataOps & Real-Time Platform"]
        direction LR
        P1["dataops-cdc-platform-blueprint\nLiquibase CI/CD → Debezium → Redpanda → ClickHouse → dbt → Contracts"]
    end

    S1 --> S2 --> S3
```

---

<details>
<summary><strong>Operating Principles</strong> — Read-Only First · Idempotent Automation · Evidence-Based Tuning · Least Privilege</summary>

1. **Read-Only First** — Inspect catalog metadata, dependency graphs, wait events, execution plans, and lock chains via non-intrusive read-only queries before mutating any database state.
2. **Idempotent Automation** — Every migration wave, Airflow DAG task, PITR drill, and schema deployment is safely re-runnable and protected by explicit pre-flight gates.
3. **Evidence-Based Tuning** — Diagnose bottlenecks with concrete before/after telemetry—wait statistics, logical reads, bloat ratios, `DBMS_XPLAN` / `EXPLAIN (ANALYZE, BUFFERS)`, and live failover timings.
4. **Least Privilege & Zero-Leak Hygiene** — Scoped service roles (`pg_monitor`, `STATS_USERS`, `DBMS_ASSERT`), row-level VPD & Unified Auditing, and strict pre-push secret/private-IP scanning across every repo.

</details>

<details>
<summary><strong>Included Security Tooling</strong> — Pre-Push Leak Guard (<code>scripts/pre_push_leak_guard.py</code>)</summary>

Zero-dependency Python 3.10+ scanner enforced across all portfolio repositories before push and in CI. Blocks commits (exit `1`) on sensitive files (`.env`, `*.bak`, `*.kdbx`, `*.pem`, `.pgpass`), hardcoded credentials/URIs, RFC 1918 private IPs, and runtime-supplied confidential blocklists (`--blocklist-file`).

```bash
python scripts/pre_push_leak_guard.py --target . --strict
python -m pytest -v
```

</details>
