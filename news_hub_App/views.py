from django.shortcuts import render
from django.http import JsonResponse
from news_hub_App.scraper.dummy import  toi ,HI
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from .models import newspapers, news_data
from .serializer import newspapersSerializer, news_dataSerializer
from rest_framework.decorators import action
from .rate_limiter import rate_limit
from .tasks import TOI_queue , HI_queue

def homepage(request):
    return render(request , "home.html")
    

class newspaper_viewset(ModelViewSet):
    queryset = newspapers.objects.all()
    serializer_class = newspapersSerializer
    
    
class get_data_viewset(ModelViewSet):
    queryset = news_data.objects.all()
    serializer_class = news_dataSerializer
    
    @action(detail=False, methods=['GET'])
    @rate_limit(max_requests=5 , timeout_time=60) 
    def scrape_data(self , request ):
        
        TOI_queue.delay()
        
        return Response({
            "message":"data scraped successfully"
        })
    @action(detail=False , methods=['GET'])
    @rate_limit(max_requests=5 , timeout_time=60)
    def hindustan_times_scraper(self , request):
        HI_queue.delay()

        return Response({
            "message":"Hindustan times scraped"
        })
                