from django.shortcuts import render, redirect
from .models import Review
from django.http import HttpResponse
from django.core.exceptions import ValidationError
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import ReviewSer
# Create your views here.

def home(request):
    complaints = Review.objects.all()
    context = {"complaints":complaints}
    return render(request,"home.html", context)

def create(request):
    if request.method == "POST":
        if not request.POST.get("complaint"):
            raise ValidationError("complaint was empty")
        Review.objects.create(complaint=request.POST.get("complaint"), count=-10)
        return redirect("home")
    return render(request, "create.form.html")

def update(request, id):
    complaint = Review.objects.get(id=id)
    if request.method == "POST":
        complaint.complaint = request.POST.get("complaint")
        complaint.save()
        return redirect("home")
    context = {"complaint": complaint}

    return render(request,"update.form.html", context)

def delete(request, id):
    review = Review.objects.get(id=id)
    review.delete()
    return redirect("home")


def getReview(request):
    reviews = Review.objects.all()
    # serializer = ReviewSer(reviews, many=True)
    # print(serializer.data)
    serializer = ReviewSer(data={"complaint":"wifi issue", "count":10})
    print(serializer.is_valid())
    if serializer.is_valid():
        print(serializer)
        return HttpResponse("Ok")
    return HttpResponse("ser")
