from django.urls import path
from .views import signup,loginFunction,loginData, getUser, logoutFun
urlpatterns = [
    path("signup/", signup, name="signupUrl"),
    path("login/", loginFunction, name="loginUrl"),
    path("loginData/", loginData, name="loginDataUrl"),
    path("get/users/", getUser),
    path("logout/", logoutFun)
]