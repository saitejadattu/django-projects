from django.shortcuts import render, redirect
from rest_framework import status
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# from rest_framework.response import Response
# from rest_framework.decorators import api_view
# Create your views here.

def signup(request):
    # print(request.method)
    if request.method == "POST":
        User.objects.create_user(username=request.POST.get("username"), password=request.POST.get("password"))
        return HttpResponse("signup")
    return render(request, "signup.html")


def loginFunction(request): 
    return render(request, "login.html")

def loginData(request):
    user = authenticate(request, username=request.GET.get("username"), password=request.GET.get("password"))
    if user is None:
        return JsonResponse({"error":"user not found"})
    print(user)
    login(request, user)
    return JsonResponse({"message":"login successful"})

@login_required(login_url="loginUrl")
def getUser(request):
    print("getusers",request.user)
    data = User.objects.values()    
    return HttpResponse(data)


def logoutFun(request):
    logout(request)

    return redirect("loginUrl")