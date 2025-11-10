from django.shortcuts import render, redirect
from .models import MyUser
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
# Create your views here.

def loginF(request):
    if request.method == "POST":
        try:
            isUserEXitInMyUserTable = MyUser.objects.get(email=request.POST.get("email"))
        except MyUser.DoesNotExist:
            return redirect("registerUrl")
        
        isPasswordMatching =  isUserEXitInMyUserTable.password == request.POST.get("password")
        if not isPasswordMatching:
            return HttpResponse("incorrect password")
        return redirect("homeUrl")
    return render(request, "login.html")


def register(request):
    if request.method == "POST":
        User.objects.create(email=request.POST.get("email"), password=request.POST.get("password"))
        return redirect("loginUrl")
    return render(request, "register.html")

def home(request):
    return render(request, "home.html")

