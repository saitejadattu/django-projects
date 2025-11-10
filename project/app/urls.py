from django.urls import path
from .views import loginF, register, home
urlpatterns  =[
    path("login/",loginF, name="loginUrl" ),
    path("register/",register, name="registerUrl" ),
    path("home/", home, name="homeUrl")
]