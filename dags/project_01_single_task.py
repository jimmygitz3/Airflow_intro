from datetime import datetime

from airflow.sdk import DAG, task


with DAG(
    dag_id="project_01_single_task",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["portfolio", "beginner"],
):

    @task
    def welcome_message():
        print("Welcome to James's Data Engineering Portfolio!")
        print("My first Apache Airflow DAG executed successfully.")

    welcome_message()