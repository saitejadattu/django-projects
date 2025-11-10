from django.db import models

# Create your models here.
class MyUser(models.Model):
    name = models.CharField(max_length=20)
    password = models.CharField(default="admin", null=True)

class Todo(models.Model):
    title = models.CharField(max_length=10)
    user_id = models.ForeignKey(MyUser, on_delete=models.CASCADE, related_name="todos")

class Course(models.Model):
    course = models.CharField(max_length=10)
    user_id = models.ManyToManyField(MyUser, related_name="courses")


