from django.contrib import admin
from .models import MyUser, Contact
# Register your models here.
admin.site.register([MyUser, Contact])