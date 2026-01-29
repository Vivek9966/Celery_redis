from celery import shared_task
import time

@shared_task
def hello_world():
    print("Hello")
    time.sleep(10)
    print("World")
