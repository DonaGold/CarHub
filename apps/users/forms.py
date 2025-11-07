from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    is_dealer = forms.BooleanField(required=False, label="Register as dealer")

    class Meta:
        model = User
        fields = ("username", "email", "is_dealer", "password1", "password2")

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("username", "email", "phone", "address", "company_name")
