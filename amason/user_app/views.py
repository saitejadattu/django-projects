from django.shortcuts import render
from django.http import HttpResponse
from .serializers import *
from rest_framework import generics
from .models import *

class register(generics.CreateAPIView):
    
    queryset = MyUser.objects.all()
    serializer_class = UserSerializer
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)