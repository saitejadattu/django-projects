from django.urls import path, include
from .views import *
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register(r'users', UserClass, basename="user")


urlpatterns = [
   path("user/create/", CreateUserMixin.as_view()),
   path("user/update/<pk>/", UpdateUserMixin.as_view()),
   path("user/create/gen/<pk>/", CreateUserGeneric.as_view()),
   path("user/create/gen/", GetUserGeneric.as_view()),
   path("", include(router.urls))
]