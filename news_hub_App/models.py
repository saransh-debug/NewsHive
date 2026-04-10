from django.db import models

# Create your models here.

class abstract_base_model(models.Model):
    created_at = models.DateTimeField(auto_now_add=True )
    updated_at = models.DateTimeField(auto_now=True )
    
    class Meta:
        abstract = True 
        ordering = ['created_at']
class newspapers(abstract_base_model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
class Category(abstract_base_model):
    name = models.CharField(max_length=200)
    
    def __str__(self):
        return self.name

class news_data(abstract_base_model):
    newspaper = models.ManyToManyField(newspapers )
    title  = models.CharField(max_length=200 )
    link = models.URLField(max_length=500 , unique=True)
    img = models.URLField(max_length=500)
    desc = models.TextField(max_length=200)
    
    def __str__(self):
        return self.title