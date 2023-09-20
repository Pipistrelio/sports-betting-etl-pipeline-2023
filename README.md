# sports-betting-etl-pipeline-2023

ETL pipeline for ingesting and normalizing betting data across multiple sources, with automated user reconciliation and Snowflake integration.  
Designed for scalable analytics in sports entertainment and gaming platforms.

---

## Overview

This project demonstrates a modular ETL architecture built around:
- **Daily ingestion** of betting and event data
- **Data normalization** and cleaning
- **Snowflake loading** with validation and data quality checks
- **Cross-platform user reconciliation** after platform migration

All components are ready for offline execution with synthetic sample data.

---

## Project Structure
sports-betting-etl-pipeline-2023/
├─ dags/
│ ├─ bet_data_pipeline.py # Daily ETL DAG for bets
│ ├─ user_merge_pipeline.py # User reconciliation DAG
├─ scripts/
│ ├─ extract_bets_api.py # Extract data from API or sample file
│ ├─ transform_normalize.py # Normalize & clean datasets
│ ├─ load_to_snowflake.py # Load data into Snowflake (with local fallback)
│ ├─ reconcile_users.py # Merge legacy and new users
│ └─ utils_logging.py # Common logging utility
├─ sql/
│ ├─ ddl_snowflake_schema.sql # DDL for Snowflake schema
│ ├─ merge_users.sql # Merge logic for user deduplication
│ ├─ analytics_views.sql # Reporting views (daily revenue, DAU)
│ └─ data_quality_checks.sql # Integrity and null checks
├─ config/
│ └─ airflow_variables.json # Default Airflow variables
├─ sample_data/
│ ├─ bets.json # Synthetic bets API data
│ ├─ legacy_users.csv # Old user base
│ └─ new_users.csv # New platform users
├─ requirements.txt
├─ .gitignore
├─ CHANGELOG.md
└─ README.md

---

## Usage

To run locally without external connections:

python scripts/extract_bets_api.py
python scripts/transform_normalize.py
python scripts/load_to_snowflake.py
python scripts/reconcile_users.py

All logs and generated outputs will be written locally.
If Snowflake credentials are not configured, results are saved to /out/bets_loaded.csv

Airflow DAGs

bet_data_pipeline — Extract, transform, and load betting data daily

user_merge_pipeline — Merge user datasets and remove duplicates

Both DAGs are scheduled daily and can run independently.



##Example SQL Views

CREATE OR REPLACE VIEW VW_DAILY_REVENUE AS
SELECT DATE_TRUNC('day', CREATED_AT) AS day, SUM(BET_AMOUNT) AS revenue
FROM BETS
GROUP BY 1;

CREATE OR REPLACE VIEW VW_ACTIVE_USERS AS
SELECT DATE_TRUNC('day', LAST_LOGIN) AS day, COUNT(DISTINCT USER_ID) AS dau
FROM USERS
GROUP BY 1;


##Requirements

pandas==1.5.2
requests==2.28.1
snowflake-connector-python==3.0.3
apache-airflow==2.5.1
python-dotenv==0.21.0
sqlalchemy==1.4.44


Install dependencies:

pip install -r requirements.txt


##Changelog

2023-03-10 — Initial DAGs and synthetic extraction logic

2023-06-22 — Added normalization, loaders, and analytics views

2023-09-17 — Introduced user merge and reconciliation pipeline

Disclaimer

This repository and its contents are for educational and demonstration purposes only.
All datasets are synthetic and do not represent any real users, systems, or data.
No proprietary or confidential information from any employer or client is included.
