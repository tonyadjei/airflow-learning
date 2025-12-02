from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

# from airflow.utils.dates import days_ago
from airflow.models.baseoperator import cross_downstream, chain

from datetime import datetime, timedelta


default_args = {"owner": "anton"}


def _my_func(execution_date):
    if execution_date.day == 14:
        raise ValueError("Error")


def _sla_miss(dagg, task_list, blocking_task_list, slas, blocking_tis):
    print(f"SLAs for dag: {dagg}: - SLAs: {slas}")


with DAG(
    "my_dag_v_1_0_0",
    start_date=datetime(2025, 11, 10),
    schedule_interval="*/2 * * * *",
    catchup=False,
    # dagrun_timeout=40,
    default_args=default_args,
    sla_miss_callback=_sla_miss,
) as dag:
    extract_a = BashOperator(
        task_id="extract_a",
        bash_command="echo 'task_a' && sleep 10",
        wait_for_downstream=True,
        sla=timedelta(seconds=5),
    )
    extract_b = BashOperator(
        task_id="extract_b",
        bash_command="echo 'task_a' && sleep 10",
        wait_for_downstream=True,
    )

    process_a = BashOperator(
        task_id="process_a",
        email=["tonyteyeadjei@gmail.com"],
        email_on_retry=True,
        email_on_failure=False,
        retries=3,
        retry_exponential_backoff=True,
        retry_delay=timedelta(seconds=10),
        bash_command="echo '{{ ti.try_number }}' && sleep 20 && exit 0",
        pool="process_tasks",
    )
    process_b = BashOperator(
        task_id="process_b",
        email=["tonyteyeadjei@gmail.com"],
        email_on_retry=True,
        email_on_failure=False,
        retries=3,
        retry_exponential_backoff=True,
        retry_delay=timedelta(seconds=10),
        bash_command="echo '{{ ti.try_number }}' && sleep 20 && exit 0",
        pool="process_tasks",
    )
    process_c = BashOperator(
        task_id="process_c",
        email=["tonyteyeadjei@gmail.com"],
        email_on_retry=True,
        email_on_failure=False,
        retries=3,
        retry_exponential_backoff=True,
        retry_delay=timedelta(seconds=10),
        bash_command="echo '{{ ti.try_number }}' && sleep 20 && exit 0",
        pool="process_tasks",
        # priority_weight=3,
    )
    clean_a = BashOperator(
        owner="anton",
        task_id="clean_a",
        bash_command="echo 'clean process_a'",
        trigger_rule="all_failed",
    )
    clean_b = BashOperator(
        owner="anton",
        task_id="clean_b",
        bash_command="echo 'clean process_b'",
        trigger_rule="all_failed",
    )
    clean_c = BashOperator(
        owner="anton",
        task_id="clean_c",
        bash_command="echo 'clean process_c'",
        trigger_rule="all_failed",
    )

    store = PythonOperator(
        task_id="store", python_callable=_my_func, depends_on_past=True
    )

    cross_downstream([extract_a, extract_b], [process_a, process_b, process_c])
    chain([process_a, process_b, process_c], [clean_a, clean_b, clean_c])
    cross_downstream([process_a, process_b, process_c], [store])
