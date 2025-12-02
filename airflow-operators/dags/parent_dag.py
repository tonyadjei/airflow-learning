from airflow.models import DAG
from datetime import datetime

from airflow.operators.bash import BashOperator
from task_group import training_groups
from airflow.operators.trigger_dagrun import TriggerDagRunOperator

default_args = {"start_date": datetime(2025, 11, 26)}

with DAG(
    "parent_dag",
    default_args=default_args,
    schedule_interval="10 * * * *",
    catchup=False,
) as dag:

    start = BashOperator(task_id="start", bash_command="echo 'start'")

    group_training_tasks = training_groups()

    # process_ml = TriggerDagRunOperator(
    #     task_id="process_ml",
    #     trigger_dag_id="target_dag",
    #     conf={"path": "opt/airflow/ml"},
    #     execution_date="{{ ds }}",  # associate the dag to be triggered with an execution_date
    #     reset_dag_run=True,  # always set this to true otherwise you can't run past non-triggered dag runs
    #     wait_for_completion=True,  # will wait for triggered DAG to complete before moving on to downstream tasks
    #     # poke_interval=60 * 2,
    #     # allowed_states=["success"], # the states for which the TriggerDagRunOperator will say that the triggered dag succeeded
    #     # failed_states=["upstream_failed", "failed"] # the states for which the TriggerDagRunOperator will say that the triggered dag failed
    # )

    end = BashOperator(task_id="end", bash_command="echo 'end'")

    # start >> group_training_tasks >> process_ml >> end
    start >> group_training_tasks >> end
