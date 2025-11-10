from rest_framework import serializers
from .models import MyUser, Contact
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
class UserSerializer(serializers.ModelSerializer):
    # profile_dp = serializers.ImageField(use_url=True, required=False)
    class Meta:
        model = MyUser
        fields = ["username", "email", "password", "profile_pic"]
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def create(self, validated_data, format=None):
        user = MyUser.objects.create(
            username = validated_data["username"],
            email = validated_data["email"],
            profile_pic = validated_data.get("profile_pic")
        )
        user.set_password(validated_data["password"])
        user.save()
        return user
        # password = validated_data.pop("password")
        # user = MyUser(**validated_data)
        # user.set_password(password)
        # user.save()
        # return user

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        
        token['username'] = user.username
        token['email'] = user.email
        token['profile_pic'] = (
            user.profile_pic.url if user.profile_pic and hasattr(user.profile_pic, "url") else None
        )

        return token
    

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ["id","name", "email", "phone", "company", "notes", "last_interaction", "created_by", "created_at", "updated_at"]
        read_only_fields = ["created_at", "updated_at", "created_by"]