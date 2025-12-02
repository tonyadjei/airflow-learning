from airflow.operators.bash import BashOperator
from airflow.utils.task_group import TaskGroup


def training_groups():
    with TaskGroup("training_group") as task_group:
        process_a = BashOperator(
            task_id="process_a", bash_command="echo 'processing task_a'"
        )
        process_b = BashOperator(
            task_id="process_b", bash_command="echo 'processing task_b'"
        )

    return task_group
