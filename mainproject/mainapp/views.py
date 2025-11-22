from django.http import JsonResponse



def get(request):
    return JsonResponse("get")

def post(request):
    return JsonResponse("post")

def put(request):
    return JsonResponse("put")

def delete(request):
    return JsonResponse("delete")