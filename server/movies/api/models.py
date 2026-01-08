from django.db import models
from django.utils.text import slugify

# Create your models here.
class Actor(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    country = models.CharField(max_length=100)
    
class viewers(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    
class Movie(models.Model):
    title = models.CharField(unique=True, max_length=200)
    release_year = models.IntegerField()
    actor = models.ForeignKey(Actor, related_name='actor', on_delete=models.CASCADE)
    viewers = models.ManyToManyField(viewers, related_name='viewer')
    slug = models.SlugField(unique=True, null=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
            
        super().save(*args, **kwargs)