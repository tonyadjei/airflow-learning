from airflow.decorators import dag, task
from datetime import datetime
import random

@dag(
    start_date=datetime(2025, 11, 30),
    schedule="@daily",
    catchup=False,
    description="Checks if a random integer between 1 and 100 is even or odd",
    tags=["random_odd_or_even"]
)
def random_odd_or_even():
    @task
    def generate_random_number():
        number = random.randint(1, 100)
        return number

    @task
    def check_even_or_odd(rand_number):
        message = "Number is even" if rand_number % 2 == 0 else "Number is odd"
        print(message)

    check_even_or_odd(generate_random_number())


random_odd_or_even()