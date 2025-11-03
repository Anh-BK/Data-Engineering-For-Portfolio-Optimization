from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from utils.tasks import _update_expected_return

with DAG(
    start_date=datetime(2023, 1, 1),
    schedule='@daily',
    catchup=False,
    dag_id='Update_expectation_return',
    tags=['stock_market']
) as dag:
    updated_stock = PythonOperator(
        task_id = 'update_expected_returns',
        python_callable=_update_expected_return,
    )

updated_stock