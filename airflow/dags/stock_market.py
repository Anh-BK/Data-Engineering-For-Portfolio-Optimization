from airflow.decorators import dag, task
from airflow import DAG
from airflow.sensors.base import PokeReturnValue
from airflow.operators.python import PythonOperator
from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from airflow.utils.log.logging_mixin import LoggingMixin
from airflow.hooks.base import BaseHook
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from utils.tasks import _get_stock_prices, _store_prices, _get_formated_csv, _load_to_dw,BUCKET_NAME, _get_stocks

from datetime import datetime
import requests

s3_hook = S3Hook(aws_conn_id="minio_s3")
s3creds = s3_hook.get_credentials()
s3conn = BaseHook.get_connection("minio_s3")

logger = LoggingMixin().log

@dag(
    start_date=datetime(2023, 1, 1),
    schedule='@daily',
    catchup=False,
    dag_id='stock_market_ingest',
    tags=['stock_market']
)
def stock_market_ingest():
    @task.sensor(poke_interval=300, timeout=1800, mode = 'poke')
    def is_api_availabe()-> PokeReturnValue:
        api = BaseHook.get_connection('stock_api')
        url = f"{api.host}{api.extra_dejson.get('endpoint', '')}"
        test_symbol = "0P0001QM99.F"

        response = requests.get(
            f"{url}{test_symbol}",
            headers=api.extra_dejson.get('headers', {}),
            timeout=30
        )
        response.raise_for_status()

        is_healthy = response.status_code < 300
        
        if is_healthy:
            logger.info(f"API is healthy at {url}")
        else:
            logger.warning(f"API returned status {response.status_code} at {url}")

        return PokeReturnValue(is_done=is_healthy, xcom_value=url)

    get_stocks = PythonOperator(
        task_id = 'get_stocks',
        python_callable = _get_stocks,
        op_kwargs={
            'schema': 'stockmarket',
            'table': 'fund'
        }
    )

    get_stock_prices = PythonOperator(
        task_id = 'get_stock_prices',
        python_callable=_get_stock_prices,
        op_kwargs={
            'base_url':'{{task_instance.xcom_pull(task_ids = "is_api_availabe")}}',
            'start_date': '2017-01-01'
        }
    )

    store_prices = PythonOperator(
        task_id = 'store_prices',
        python_callable = _store_prices,
        op_kwargs = {"task_name": "get_stock_prices"}
    )

    format_prices = SparkSubmitOperator(
        task_id='formated_job',
        application='/opt/spark/apps/stock_transform.py',
        conn_id='spark_cluster',
        application_args=[
            '--aws-access-key-id', s3creds.access_key,
            '--aws-secret-access-key', s3creds.secret_key,
            '--endpoint', s3conn.extra_dejson.get('endpoint_url'),
            '--input-path', f"stock-market/raw_prices",
            '--output-path', f"stock-market/formatted_prices"
        ],
    )

    get_formated_prices = PythonOperator(
        task_id='get_formated_prices',
        python_callable=_get_formated_csv,
        op_kwargs = {
            'path': f"stock-market/formatted_prices"
        }
    )

    load_to_dw =PythonOperator(
        task_id='load_to_dw',
        python_callable=_load_to_dw,
        op_kwargs= {
            'task_name': "get_formated_prices",
            'schema': 'stockmarket',
            'table': 'stock_price',
        }
    )

    is_api_availabe() >> get_stocks >> get_stock_prices >> store_prices >> format_prices >> get_formated_prices >> load_to_dw

_ = stock_market_ingest()