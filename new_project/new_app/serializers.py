from rest_framework import serializers
from .models import Review
class ReviewSer(serializers.Serializer):
   id = serializers.IntegerField(read_only=True)
   complaint = serializers.CharField()
   count = serializers.IntegerField()
