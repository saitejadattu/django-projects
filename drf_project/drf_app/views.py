from django.shortcuts import render
from rest_framework.decorators import api_view
from django.http import HttpResponse
import jwt
from rest_framework.response import Response
from rest_framework import status
from .models import MyUser
from functools import wraps
from bcrypt import checkpw, hashpw, gensalt
from rest_framework.exceptions import NotFound

# Create your views here.


def authorized_roles(roles):
    def login_required(f):
        @wraps(f)
        def decorated(request,*args,**kwargs):
            if not "Authorization" in request.headers:
                return Response({"error":"Token required"}, status=status.HTTP_401_UNAUTHORIZED)
            try:
                token = request.headers.get("Authorization").split(" ")[1]
                # print(token)
                payload = jwt.decode(token, "JWT_SECRET", algorithms=["HS256"])
                print(payload, roles)
                if not payload.get("role") in roles:
                    return Response({"error":f"${roles} Not Authorized"}, status=status.HTTP_401_UNAUTHORIZED)
            except IndexError:
                return Response({"error":"Invalid Token"}, status=status.HTTP_401_UNAUTHORIZED)
            except jwt.ExpiredSignatureError:
                return Response({"error":"Invalid Token"}, status=status.HTTP_401_UNAUTHORIZED)
            # print(jwt.decode(token, "JWT_SECRET", algorithms=["HS256"]))
            return f(request,*args, **kwargs)
        return decorated
    return login_required


@api_view(["POST"])
def signup(request):
    MyUser.objects.create(**{**request.data, "password": hashpw(request.data.get("password").encode("utf-8"), gensalt()).decode("utf-8")})
    # print({**request.data, "password": hashpw(request.data.get("password").encode("utf-8"), gensalt()).decode("utf-8")})
    return Response({"msg": "register successful"}, status=status.HTTP_201_CREATED)

@api_view(["POST"])
def login(request):
    isUser = MyUser.objects.get(email=request.data.get("email"))
    if not isUser:
        return Response({"error": "User Not Found"}, status=status.HTTP_404_NOT_FOUND)
    payload = {
        "id": isUser.id, "role":isUser.role
    }
    token = jwt.encode(payload, "JWT_SECRET", algorithm="HS256")
    # print(jwt.decode(token,"JWT_SECRET", algorithms=["HS256"]))
    return Response({"msg": "login successful", "jwtToken": token}, status=status.HTTP_200_OK)


@api_view(["GET"])
# @authorized_roles(["dealer"])
def get_user(request):
    # user = MyUser.objects.get(id=4)
    # user.role = "dealer"
    # user.save()
    print(MyUser.objects.values())
    return Response({"msg":"authenticated user"})

@api_view(["DELETE"])
# @authorized_roles(["dealer"])
def delete_user(request, id):
    # user = MyUser.objects.get(id=4)
    # user.role = "dealer"
    # user.save()
    try:
        user = MyUser.objects.get(id=id)
    except MyUser.DoesNotExist:
        raise NotFound("user not found")
    user.delete()
    return Response({"msg":"user deleted"})
    
