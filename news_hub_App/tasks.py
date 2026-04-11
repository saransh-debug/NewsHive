from celery import Celery ,  shared_task
from .scraper.dummy import toi , HI
app = Celery('tasks', broker='pyamqp://guest@localhost//')

@shared_task
def add(x, y):
    return x + y

@shared_task
def TOI_queue():
    print("Toi queue task intialized")
    toi()

@shared_task
def HI_queue():
    print("HI task intialized")
    HI()