from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.main_login, name="main_login"),
    path("register/", views.main_register, name="main_register")
]