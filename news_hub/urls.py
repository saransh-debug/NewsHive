
from django.contrib import admin
from django.urls import path , include
from news_hub_App.views import newspaper_viewset , get_data_viewset , homepage

from rest_framework import routers

# Create your views here.


router = routers.SimpleRouter()
router.register('newspapers' , newspaper_viewset) 
router.register('news_data' , get_data_viewset)

urlpatterns = [
    path("", homepage , name="homepage"),
    path('admin/', admin.site.urls),
    path('api/' , include(router.urls))
    
]
