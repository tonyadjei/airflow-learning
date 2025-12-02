from airflow.models import DAG
from airflow.operators.datetime import BranchDateTimeOperator
from airflow.operators.dummy import DummyOperator
from airflow.operators.bash import BashOperator
from airflow.sensors.external_task import ExternalTaskSensor

from datetime import datetime, timedelta


default_args = {"start_date": datetime(2025, 11, 26)}


# task instance context is passed as an argument to the function
def _my_delta(execution_date):
    return [
        execution_date - timedelta(minutes=5),
        execution_date - timedelta(minutes=15),
    ]


with DAG(
    "target_dag",
    catchup=False,
    default_args=default_args,
    schedule_interval="15 * * * *",
) as dag:
    # is_in_timeframe = BranchDateTimeOperator(
    #     task_id="is_in_timeframe",
    #     follow_task_ids_if_true=["move_forward"],
    #     follow_task_ids_if_false=["end"],
    #     target_lower=datetime(2025, 11, 20),
    #     target_upper=datetime(2025, 11, 30),
    #     use_task_execution_date=True,
    # )
    #
    # move_forward = DummyOperator(task_id="move_forward")
    # end = DummyOperator(task_id="end")
    #
    # is_in_timeframe >> [move_forward, end]

    # NOTE: execution_date of the dag of the 'waiting_end_parent_dag' sensor below should be the same
    # NOTE: as the execution_date of the dag in which the external task (end) is in.
    waiting_end_parent_dag = ExternalTaskSensor(
        task_id="waiting_end_parent_dag",
        external_dag_id="parent_dag",
        external_task_id="end",
        # NOTE: you can't use both <execution_delta> and <execution_date_fn>, use one or the other
        # NOTE: if you want the timedelta to be added instead of subtracted from the DAG's execution date, place a minus before it
        # e.g. execution_delta=-timedelta(minutes=5)
        execution_delta=timedelta(minutes=5),
        # NOTE: execution_date_fn=_my_delta, # you can also define a function to return a list of execution_date (to check against for the external task)
        # NOTE: it's always good practice to set a timeout when using sensors so they don't wait or block your DAG runs forever
        timeout=5 * 60,  # e.g. this is set to 5 minutes
        # NOTE: it's also good practice to set <mode='reschedule'> so that you don't keep the worker slot forever
        # NOTE: and also to prevent deadlocks and wasting resources
        mode="reschedule",
    )

    process_ml = BashOperator(task_id="process_ml", bash_command="echo 'processing ml'")

    waiting_end_parent_dag >> process_ml
