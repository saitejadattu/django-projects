from rest_framework import mixins, generics, viewsets
from .models import MyUser
from .serializers import MyUserSer

class CreateUserMixin(mixins.CreateModelMixin,mixins.ListModelMixin, generics.GenericAPIView):
    queryset = MyUser.objects.all()
    serializer_class = MyUserSer
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
class UpdateUserMixin(mixins.DestroyModelMixin, mixins.UpdateModelMixin, mixins.RetrieveModelMixin, generics.GenericAPIView):
    queryset = MyUser.objects.all()
    serializer_class = MyUserSer
    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)
    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)
    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

class CreateUserGeneric(generics.RetrieveUpdateDestroyAPIView):
    queryset = MyUser.objects.all()
    serializer_class = MyUserSer

class GetUserGeneric(generics.ListCreateAPIView):
    queryset = MyUser.objects.all()
    serializer_class = MyUserSer
    
class UserClass(viewsets.ModelViewSet):
    queryset = MyUser.objects.all()
    serializer_class = MyUserSer 