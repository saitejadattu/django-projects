from rest_framework import serializers
from .models import *
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User

class MyUserSer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=20)
    password = serializers.CharField()


    def create(self, validated_data):
        validated_data["password"] = make_password(validated_data.get("password"))
        return MyUser.objects.create(**validated_data)
    def update(self, old_data, update):
        for attr, value in update.items():
            setattr(old_data, attr, value)
        old_data.save()
        return old_data
    # def validate(self, value):
    #     if value.get("name").isdigit():
    #         raise serializers.ValidationError({"name":"name can't be integer"})
    #     if len(value.get("name"))<6:
    #         raise serializers.ValidationError({"name":"name should be 6 characters or more"})
    #     return value
    def validate_name(self, value):
        if value.isdigit():
            raise serializers.ValidationError("name can't be integer")
        return value
class UserSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    username = serializers.CharField()
    password = serializers.CharField()
    # is_superuser = serializers.BooleanField()
    def create(self, data):
        print(data)
        return User.objects.create_user(**data)

class TodoSer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = "__all__"
        