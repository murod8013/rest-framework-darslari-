from django.db import models
from rest_framework import serializers

# Create your models here.

class MenuItem(models.Model):


    title = models.CharField(max_length=100)
    ingredients = models.TextField()
    description = models.TextField()
    price = models.DecimalField(decimal_places=5, max_digits=10)

    def __str__(self):
        return self.title

class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name



