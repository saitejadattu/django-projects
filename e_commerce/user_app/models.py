from django.db import models

# Create your models here.
class MyUser(models.Model):
    name = models.CharField(max_length=20, null=False, unique=True)
    email = models.EmailField(null=False, unique=True)
    password = models.CharField(max_length=30, null=False)
    role = models.CharField(max_length=10, default="User", null=False)
