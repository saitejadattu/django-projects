from rest_framework import serializers 
from .models import MyUser, Posts
import bcrypt
class MyUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyUser
        fields = "__all__"
    

    def create(self, validated_data):
        password = validated_data.pop('password')
        hashed_pass = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        validated_data["password"] = hashed_pass.decode("utf-8")
        return MyUser.objects.create(**validated_data)


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Posts
        fields = "__all__"