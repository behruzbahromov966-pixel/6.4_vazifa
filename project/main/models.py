from django.db import models
from datetime import datetime

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Category: {self.name}, Pk: {self.pk}"

class New(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()
    published = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='images/', blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"Title:{self.title}, Published: {self.published}"