from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=100)
    year = models.IntegerField()
    genre = models.CharField(max_length=100)
    desc = models.TextField()
    duration = models.CharField()
    
    def __str__(self):
        return self.title
    