from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from scripts.reconcile_users import reconcile_users

default_args = {
    "owner": "data_team",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="user_merge_pipeline",
    default_args=default_args,
    schedule_interval="@daily",
    start_date=datetime(2023, 9, 1),
    catchup=False,
    tags=["merge", "users"],
) as dag:

    merge = PythonOperator(
        task_id="reconcile_users",
        python_callable=reconcile_users,
    )
