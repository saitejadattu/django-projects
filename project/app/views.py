from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import CustomUser
from .model_forms import UserModelForm
# Create your views here.
def create(request):
    # print(request.POST, request.FILES)
    form = UserModelForm()
    if request.method == "POST":
        print(request.POST)
        CustomUser.objects.create_user(username=request.POST.get("username"), password=request.POST.get("password"), image=request.POST.get("image"))
        return JsonResponse({"err": "ok"})
    return render(request, "create.html", {"form":form})