from rest_framework import serializers
from .models import newspapers, news_data


class newspapersSerializer(serializers.ModelSerializer):
    class Meta:
        model = newspapers
        fields = ["name"]
        
class news_dataSerializer(serializers.ModelSerializer):
    newspaper = newspapersSerializer(many=True)
    class Meta:
        model = news_data
        fields = '__all__'