from django.urls import path 
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import *
urlpatterns = [
    path("login/", login, name="login"),
    path("signup/",signup, name="signup"),
    path("auth/", get_user),
    path("user/<id>/", delete_user),
]