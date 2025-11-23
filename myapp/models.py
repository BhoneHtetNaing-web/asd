from django.db import models

# Create your models here.

class BannerModel(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='banner',null=True,blank=True)
    video = models.FileField(upload_to='banner',null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Notemodel(models.Model):
    note = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class AboutMe(models.Model):
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=300)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now_add=True)