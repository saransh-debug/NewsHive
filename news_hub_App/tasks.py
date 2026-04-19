from celery import Celery ,  shared_task
from .scraper.dummy import toi , HI
app = Celery('tasks', broker='pyamqp://guest@localhost//')
from django_celery_beat.models import PeriodicTask , IntervalSchedule , PeriodicTasks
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
    

schedule , created = IntervalSchedule.objects.update_or_create(
    every = 1 , 
    period = IntervalSchedule.MINUTES
)
PeriodicTask.objects.update_or_create(
    interval = schedule , 
    name = "ToI Period_1" , 
     task = 'news_hub_App.tasks.TOI_queue'
    
)
PeriodicTask.objects.update_or_create(
    interval = schedule , 
    name="HT_scheduler" , 
    task = "news_hub_App.tasks.HI_queue"
)