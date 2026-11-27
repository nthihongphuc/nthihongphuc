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

<p align="center">
  <a href="https://github.com/nthihongphuc/pg-ha-pitr-observability-lab">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/card-1-pgha-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/cards/card-1-pgha-light.svg" />
      <img alt="pg-ha-pitr-observability-lab" src="assets/cards/card-1-pgha-dark.svg" width="48.8%" />
    </picture>
  </a>
  &nbsp;
  <a href="https://github.com/nthihongphuc/dataops-cdc-platform-blueprint">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/card-2-cdc-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/cards/card-2-cdc-light.svg" />
      <img alt="dataops-cdc-platform-blueprint" src="assets/cards/card-2-cdc-dark.svg" width="48.8%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://github.com/nthihongphuc/mssql-to-pg-parity-kit">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/card-3-parity-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/cards/card-3-parity-light.svg" />
      <img alt="mssql-to-pg-parity-kit" src="assets/cards/card-3-parity-dark.svg" width="48.8%" />
    </picture>
  </a>
  &nbsp;
  <a href="https://github.com/nthihongphuc/mssql-wave-migration-kit">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/card-4-waves-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/cards/card-4-waves-light.svg" />
      <img alt="mssql-wave-migration-kit" src="assets/cards/card-4-waves-dark.svg" width="48.8%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://github.com/nthihongphuc/db-ops-automation-airflow">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/card-5-airflow-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/cards/card-5-airflow-light.svg" />
      <img alt="db-ops-automation-airflow" src="assets/cards/card-5-airflow-dark.svg" width="48.8%" />
    </picture>
  </a>
  &nbsp;
  <a href="https://github.com/nthihongphuc/oracle-dba-security-tuning-lab">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/card-6-oracle-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/cards/card-6-oracle-light.svg" />
      <img alt="oracle-dba-security-tuning-lab" src="assets/cards/card-6-oracle-dark.svg" width="48.8%" />
    </picture>
  </a>
</p>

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
