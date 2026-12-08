<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg" />
    <img alt="Nguyễn Thị Hồng Phúc — Database Administrator · DataOps & Data Platform" src="assets/hero-dark.svg" width="100%" />
  </picture>
</div>

<p align="center">
  <a href="https://nthihongphuc.github.io"><img src="https://img.shields.io/badge/Portfolio_Hub-nthihongphuc.github.io-0969DA?style=flat-square&labelColor=161B22&logo=astro&logoColor=white" alt="Portfolio Website" height="24" /></a>&nbsp;
  <a href="https://www.linkedin.com/in/nthphuc/"><img src="https://img.shields.io/badge/LinkedIn-nthphuc-0A66C2?style=flat-square&labelColor=161B22&logo=linkedin&logoColor=white" alt="LinkedIn" height="24" /></a>&nbsp;
  <a href="mailto:nthphuc0503@gmail.com"><img src="https://img.shields.io/badge/Email-nthphuc0503%40gmail.com-30363D?style=flat-square&labelColor=161B22&logo=gmail&logoColor=white" alt="Email" height="24" /></a>&nbsp;
  <a href="https://github.com/nthihongphuc/nthihongphuc/actions/workflows/ci.yml"><img src="https://img.shields.io/badge/CI-8%2F8_Passing-238636?style=flat-square&labelColor=161B22&logo=githubactions&logoColor=white" alt="CI Status" height="24" /></a>
</p>

> Most of my day-to-day production work lives in private company repositories. Below are clean-room labs, migration utilities, and automation tools built around problems I actually deal with across SQL Server, PostgreSQL, Oracle, and ClickHouse.

### Selected Portfolio

<sub>Six clean-room repositories with automated CI, live-verified drills, and full case studies at <a href="https://nthihongphuc.github.io/projects/">nthihongphuc.github.io/projects</a>.</sub>

<table width="100%">
  <tbody>
    <tr>
      <td width="50%" valign="top">
        <a href="https://github.com/nthihongphuc/pg-ha-pitr-observability-lab">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="assets/thumbs/thumb-1-pgha-dark.svg" />
            <source media="(prefers-color-scheme: light)" srcset="assets/thumbs/thumb-1-pgha-light.svg" />
            <img alt="PostgreSQL 16 HA, PgBouncer, pgBackRest PITR &amp; pg_rewind topology" src="assets/thumbs/thumb-1-pgha-dark.svg" width="100%" />
          </picture>
        </a>
        <br/><br/>
        <a href="https://github.com/nthihongphuc/pg-ha-pitr-observability-lab"><strong>pg-ha-pitr-observability-lab</strong></a><br/>
        Streaming Primary/Standby cluster with PgBouncer transaction pooling, <code>pgBackRest</code> PITR, failover, <code>pg_rewind</code> rejoin, and Grafana observability.<br/><br/>
        <code>1,666 TPS</code> &middot; <code>6.82s PITR</code> &middot; <code>1.47s failover</code> &middot; <code>6.45s rewind</code><br/>
        <sub><a href="https://github.com/nthihongphuc/pg-ha-pitr-observability-lab">Source &#8599;</a> &nbsp;&middot;&nbsp; <a href="https://nthihongphuc.github.io/projects/pg-ha-pitr-observability-lab/">Case Study &#8599;</a> &nbsp;&middot;&nbsp; PG16 &middot; PgBouncer &middot; Prometheus</sub>
      </td>
      <td width="50%" valign="top">
        <a href="https://github.com/nthihongphuc/dataops-cdc-platform-blueprint">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="assets/thumbs/thumb-2-cdc-dark.svg" />
            <source media="(prefers-color-scheme: light)" srcset="assets/thumbs/thumb-2-cdc-light.svg" />
            <img alt="PostgreSQL to Debezium, Redpanda, ClickHouse &amp; dbt CDC pipeline" src="assets/thumbs/thumb-2-cdc-dark.svg" width="100%" />
          </picture>
        </a>
        <br/><br/>
        <a href="https://github.com/nthihongphuc/dataops-cdc-platform-blueprint"><strong>dataops-cdc-platform-blueprint</strong></a><br/>
        Logical CDC from PostgreSQL to ClickHouse <code>ReplacingMergeTree</code> with Liquibase, <code>sqlglot</code> zero-downtime lint, <code>dbt</code> models, and YAML data contracts.<br/><br/>
        <code>443.8ms CDC</code> &middot; <code>0-restart DDL</code> &middot; <code>42/42 dbt</code> &middot; <code>40 tests</code><br/>
        <sub><a href="https://github.com/nthihongphuc/dataops-cdc-platform-blueprint">Source &#8599;</a> &nbsp;&middot;&nbsp; <a href="https://nthihongphuc.github.io/projects/dataops-cdc-platform-blueprint/">Case Study &#8599;</a> &nbsp;&middot;&nbsp; Debezium &middot; Redpanda &middot; ClickHouse</sub>
      </td>
    </tr>
    <tr>
      <td width="50%" valign="top">
        <a href="https://github.com/nthihongphuc/mssql-to-pg-parity-kit">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="assets/thumbs/thumb-3-parity-dark.svg" />
            <source media="(prefers-color-scheme: light)" srcset="assets/thumbs/thumb-3-parity-light.svg" />
            <img alt="SQL Server to PostgreSQL read-only snapshot parity workflow" src="assets/thumbs/thumb-3-parity-dark.svg" width="100%" />
          </picture>
        </a>
        <br/><br/>
        <a href="https://github.com/nthihongphuc/mssql-to-pg-parity-kit"><strong>mssql-to-pg-parity-kit</strong></a><br/>
        Read-only 5-layer reconciliation across SQL Server and PostgreSQL via immutable JSON snapshots, canonical type mapping, and live capture CLI.<br/><br/>
        <code>210.7ms capture</code> &middot; <code>13 RO queries</code> &middot; <code>84 tests</code><br/>
        <sub><a href="https://github.com/nthihongphuc/mssql-to-pg-parity-kit">Source &#8599;</a> &nbsp;&middot;&nbsp; <a href="https://nthihongphuc.github.io/projects/mssql-to-pg-parity-kit/">Case Study &#8599;</a> &nbsp;&middot;&nbsp; Python &middot; sqlglot &middot; MSSQL &middot; PG</sub>
      </td>
      <td width="50%" valign="top">
        <a href="https://github.com/nthihongphuc/mssql-wave-migration-kit">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="assets/thumbs/thumb-4-waves-dark.svg" />
            <source media="(prefers-color-scheme: light)" srcset="assets/thumbs/thumb-4-waves-light.svg" />
            <img alt="SQL Server dependency graph and dbatools gated wave migration" src="assets/thumbs/thumb-4-waves-dark.svg" width="100%" />
          </picture>
        </a>
        <br/><br/>
        <a href="https://github.com/nthihongphuc/mssql-wave-migration-kit"><strong>mssql-wave-migration-kit</strong></a><br/>
        Read-only DMV discovery, Tarjan SCC cross-DB dependency planner, LPT cutover SLA estimator, and AST-verified <code>dbatools</code> 2.x PowerShell scripts.<br/><br/>
        <code>6/6 PS AST ok</code> &middot; <code>Tarjan SCC</code> &middot; <code>LPT SLA</code> &middot; <code>54 tests</code><br/>
        <sub><a href="https://github.com/nthihongphuc/mssql-wave-migration-kit">Source &#8599;</a> &nbsp;&middot;&nbsp; <a href="https://nthihongphuc.github.io/projects/mssql-wave-migration-kit/">Case Study &#8599;</a> &nbsp;&middot;&nbsp; MSSQL &middot; dbatools &middot; PowerShell</sub>
      </td>
    </tr>
    <tr>
      <td width="50%" valign="top">
        <a href="https://github.com/nthihongphuc/db-ops-automation-airflow">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="assets/thumbs/thumb-5-airflow-dark.svg" />
            <source media="(prefers-color-scheme: light)" srcset="assets/thumbs/thumb-5-airflow-light.svg" />
            <img alt="Airflow DAGs and standalone DBA triage CLI architecture" src="assets/thumbs/thumb-5-airflow-dark.svg" width="100%" />
          </picture>
        </a>
        <br/><br/>
        <a href="https://github.com/nthihongphuc/db-ops-automation-airflow"><strong>db-ops-automation-airflow</strong></a><br/>
        Scheduled multi-DBMS Airflow DAGs paired with a standalone incident-triage CLI for backup SLA checks, index tuning, and live PG bloat remediation.<br/><br/>
        <code>34.62% &#8594; 0% bloat</code> &middot; <code>invalid idx drill</code> &middot; <code>48 tests</code><br/>
        <sub><a href="https://github.com/nthihongphuc/db-ops-automation-airflow">Source &#8599;</a> &nbsp;&middot;&nbsp; <a href="https://nthihongphuc.github.io/projects/db-ops-automation-airflow/">Case Study &#8599;</a> &nbsp;&middot;&nbsp; Airflow &middot; CLI &middot; MSSQL &middot; PG16</sub>
      </td>
      <td width="50%" valign="top">
        <a href="https://github.com/nthihongphuc/oracle-dba-security-tuning-lab">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="assets/thumbs/thumb-6-oracle-dark.svg" />
            <source media="(prefers-color-scheme: light)" srcset="assets/thumbs/thumb-6-oracle-light.svg" />
            <img alt="Oracle 23ai Free PDB four-pillar architecture" src="assets/thumbs/thumb-6-oracle-dark.svg" width="100%" />
          </picture>
        </a>
        <br/><br/>
        <a href="https://github.com/nthihongphuc/oracle-dba-security-tuning-lab"><strong>oracle-dba-security-tuning-lab</strong></a><br/>
        Four-pillar Oracle 23ai Free PDB lab covering <code>DBMS_ASSERT</code> RBAC, <code>SYS_CONTEXT</code> VPD, lock-ordered OLTP tuning, RMAN PITR, and <code>CON_ID</code> diagnostics.<br/><br/>
        <code>4 PDB pillars</code> &middot; <code>VPD + XPLAN</code> &middot; <code>RMAN DR</code> &middot; <code>53 tests</code><br/>
        <sub><a href="https://github.com/nthihongphuc/oracle-dba-security-tuning-lab">Source &#8599;</a> &nbsp;&middot;&nbsp; <a href="https://nthihongphuc.github.io/projects/oracle-dba-security-tuning-lab/">Case Study &#8599;</a> &nbsp;&middot;&nbsp; Oracle 23ai &middot; PL/SQL &middot; RMAN</sub>
      </td>
    </tr>
  </tbody>
</table>

### Architecture Overview

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/arch-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/arch-light.svg" />
    <img alt="End-to-End DBA, DataOps & Data Platform Architecture" src="assets/arch-dark.svg" width="100%" />
  </picture>
</div>

### Technical Stack

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/stack-light.svg" />
    <img alt="Technical Stack Matrix" src="assets/stack-dark.svg" width="100%" />
  </picture>
</div>

---

<details>
<summary><strong>Live CI Matrix &amp; Pre-Push Security Tooling</strong> — 8/8 GitHub Actions + <code>pre_push_leak_guard.py</code></summary>

<br/>

| Repository | Live CI | Automated Scope |
| :--- | :---: | :--- |
| [nthihongphuc.github.io](https://github.com/nthihongphuc/nthihongphuc.github.io) | [![Deploy](https://github.com/nthihongphuc/nthihongphuc.github.io/actions/workflows/deploy.yml/badge.svg)](https://github.com/nthihongphuc/nthihongphuc.github.io/actions/workflows/deploy.yml) | Astro 5 + Vitest + `astro check` + Dist Verify + GitHub Pages |
| [pg-ha-pitr-observability-lab](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab) | [![CI](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/pg-ha-pitr-observability-lab/actions/workflows/ci.yml) | 9 `pytest` + `pg_rewind` / PITR / Prom / Grafana guards |
| [dataops-cdc-platform-blueprint](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint) | [![CI](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint/actions/workflows/dataops-ci.yml/badge.svg)](https://github.com/nthihongphuc/dataops-cdc-platform-blueprint/actions/workflows/dataops-ci.yml) | 40 `pytest` + Zero-Downtime Linter (`ZD001–ZD007`) + Data Contracts |
| [mssql-to-pg-parity-kit](https://github.com/nthihongphuc/mssql-to-pg-parity-kit) | [![CI](https://github.com/nthihongphuc/mssql-to-pg-parity-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/mssql-to-pg-parity-kit/actions/workflows/ci.yml) | 84 `pytest` + Read-Only Live Capturer + 13 `sqlglot` Queries |
| [mssql-wave-migration-kit](https://github.com/nthihongphuc/mssql-wave-migration-kit) | [![CI](https://github.com/nthihongphuc/mssql-wave-migration-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/mssql-wave-migration-kit/actions/workflows/ci.yml) | 54 `pytest` + LPT Cutover Estimator + PowerShell AST |
| [db-ops-automation-airflow](https://github.com/nthihongphuc/db-ops-automation-airflow) | [![CI](https://github.com/nthihongphuc/db-ops-automation-airflow/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/db-ops-automation-airflow/actions/workflows/ci.yml) | 48 `pytest` + Standalone Triage CLI + Airflow DAG AST |
| [oracle-dba-security-tuning-lab](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab) | [![CI](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/oracle-dba-security-tuning-lab/actions/workflows/ci.yml) | 53 `pytest` + Security, OLTP Tuning, RMAN & Day-2 Diagnostics |
| [nthihongphuc](https://github.com/nthihongphuc/nthihongphuc) | [![CI](https://github.com/nthihongphuc/nthihongphuc/actions/workflows/ci.yml/badge.svg)](https://github.com/nthihongphuc/nthihongphuc/actions/workflows/ci.yml) | 39 `pytest` + 18 SVG XML + Strict Leak Guard |

```bash
python scripts/pre_push_leak_guard.py --target . --strict
python -m pytest -v
```

</details>
