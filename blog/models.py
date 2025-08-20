from django.db import models

# Create your models here.

from django.db import models
from django.db.models import Model, ImageField, ForeignKey, CASCADE
from django.db.models.fields import CharField, IntegerField


class Author(models.Model):
    name = models.CharField(max_length=100)
    # ... other fields

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    # ... other fields

    def __str__(self):
        return self.title



class Category(Model):
    name = CharField(max_length=255)




class Products(Model):
    name = CharField(max_length=255)
    quantity = IntegerField(default=1)
    image = ImageField(upload_to='products/')


class User(Model):
    first_name = CharField(max_length=255)
    last_name = CharField(max_length=255)
    age = IntegerField(null=True, blank=True)
    phone_number = CharField(max_length=255, unique=True)


class Order(Model):
    user = ForeignKey(User, CASCADE, related_name="orders")
    product = ForeignKey(Products, CASCADE, related_name="orders")
    quantity = IntegerField()


















