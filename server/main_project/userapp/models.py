from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
# Create your models here.
class MyUser(AbstractUser):
    email = models.EmailField(unique=True, null=True)
    profile_pic = models.ImageField(null=True, blank=True, upload_to='profile_pics/')

class Contact(models.Model):
    name = models.CharField(max_length=100, blank=False, null=False)
    email= models.EmailField(blank=False, null=False, unique=True)
    phone = models.IntegerField(null=True, blank=True,
        validators=[
            RegexValidator(
                regex=r'^\d{10}$',
                message="Phone number must be exactly 10 digits.",
            )
        ])
    company = models.CharField(blank=False, null=False)
    notes = models.CharField(null=True)
    created_by = models.ForeignKey(MyUser, on_delete=models.CASCADE, related_name="user_contacts", null=False, blank=False)
    created_at = models.DateField(auto_now_add=True, null=True)
    updated_at = models.DateField(auto_now=True, null=True)
    last_interaction = models.DateField(null=True, blank=True)