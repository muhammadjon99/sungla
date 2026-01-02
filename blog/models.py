from django.db import models
from django.urls import reverse

# Create your models here.
class Home(models.Model):
    title = models.CharField(max_length=100)
    text = models.TextField()
    img = models.ImageField(upload_to='home/')

    def __str__(self):
        return self.title

class About(models.Model):
    title = models.CharField(max_length=100)
    text = models.TextField()
    img = models.ImageField(upload_to='about/')

    def __str__(self):
        return self.title


class Shop(models.Model):
    title = models.CharField(max_length=100)
    text = models.TextField()
    img = models.ImageField(upload_to='shop/')
    slug = models.SlugField()

    def get_absolute_url(self):
        return reverse('detail', args=[self.slug])

    def __str__(self):
        return self.title

class sharx(models.Model):
    title = models.CharField(max_length=100)
    text = models.TextField()
    img = models.ImageField(upload_to='sharx/')
    def __str__(self):
        return self.title