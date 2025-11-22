from django.db import models

# Create your models here.

class Authors(models.Model):
    name = models.CharField(max_length=20, null=False, unique=True)
    age = models.IntegerField(null=False)
    password = models.CharField(max_length=50, null=True)

class Books(models.Model):
    name = models.CharField(max_length=50, null=False, unique=True)
    genre = models.CharField(max_length=20, null=True)
    author_id = models.ManyToManyField(Authors, related_name="books")