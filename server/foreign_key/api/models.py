from django.db import models

# Create your models here.
class Actor(models.Model):
    name = models.CharField(max_length=100, unique=True)
    age = models.PositiveIntegerField()
    
    def __str__(self):
        return self.name
    
class Viewer(models.Model):
    name = models.CharField(max_length=100, unique=True)
    country = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
    
class Movie(models.Model):
    title = models.CharField(max_length=100, unique=True)
    release_year = models.IntegerField()
    actor = models.ForeignKey(Actor, related_name='movies', on_delete=models.CASCADE)
    viewers = models.ManyToManyField(Viewer, related_name='movies')
    
    def __str__(self):
        return self.title
