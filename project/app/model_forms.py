from django.forms import ModelForm
from .models import CustomUser

class UserModelForm(ModelForm):
    class Meta:
        model = CustomUser
        fields = ["username", "password", "image"]
