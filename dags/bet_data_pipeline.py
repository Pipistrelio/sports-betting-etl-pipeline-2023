from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from scripts.extract_bets_api import extract_bets
from scripts.transform_normalize import transform_bets
from scripts.load_to_snowflake import load_bets_to_snowflake

default_args = {
    "owner": "data_team",
    "depends_on_past": False,
    "email_on_failure": True,
    "email": ["alerts@rockyourdata.com"],
    "retries": 1,
    "retry_delay": timedelta(minutes=10),
}

with DAG(
    dag_id="bet_data_pipeline",
    default_args=default_args,
    schedule_interval="@daily",
    start_date=datetime(2023, 3, 1),
    catchup=False,
    tags=["etl", "bets"],
) as dag:

    extract = PythonOperator(
        task_id="extract_bets",
        python_callable=extract_bets,
    )

    transform = PythonOperator(
        task_id="transform_bets",
        python_callable=transform_bets,
    )

    load = PythonOperator(
        task_id="load_bets_to_snowflake",
        python_callable=load_bets_to_snowflake,
    )

    extract >> transform >> load
