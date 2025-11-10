from django.urls import path
from .views import *

urlpatterns = [
    path('home/', home, name="home"),
    path('create/', create, name="create"),
    path('update/<id>/', update, name='update'),
    path("delete/<id>/", delete, name="delete"),
    path("get/review/", getReview, name="getReview")
]