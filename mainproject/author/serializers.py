from rest_framework import serializers
from .models import Authors, Books
import bcrypt

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Authors
        fields = "__all__"


    def create(self, validated_data):
        password = validated_data.pop("password")
        hashPass = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        validated_data["password"] = hashPass.decode("utf-8")
        return Authors.objects.create(**validated_data)


class BooksSerializer(serializers.ModelSerializer):
    author_ids = serializers.PrimaryKeyRelatedField(
        queryset = Authors.objects.all(),
        many = True,
        source = 'author_id'
    )
    authors = AuthorSerializer(source="author_id", many=True, read_only=True)
    # print(authors)
    class Meta:
        model = Books
        fields = ["name", "genre", "author_ids", "authors"]

 