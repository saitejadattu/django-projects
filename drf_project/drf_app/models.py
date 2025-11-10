from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class MyUser(models.Model):
    roleChoices = [
        ("admin", "Admin"),
        ("dealer","Dealer"),
        ( "client", "Client")
    ]
    email = models.CharField(null=True, unique=True)
    password = models.CharField(null=True)
    role = models.CharField(choices=roleChoices, default="client")
    

class UClone(models.Model):
    title= models.CharField(max_length=20, null=True)
    def __str__(self):
        return f"{self.title}"
    



