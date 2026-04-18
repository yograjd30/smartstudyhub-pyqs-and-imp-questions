from django.db import models
from django.contrib.auth.models import User

class Paper(models.Model):
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    file = models.FileField(upload_to='papers/')
    is_premium = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title

class Note(models.Model):
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    file = models.FileField(upload_to='notes/')
    
    def __str__(self):
        return self.title