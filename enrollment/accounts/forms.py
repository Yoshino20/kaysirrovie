from django import forms 
from django.contrib.auth.models import User 
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    enmail = forms.EmailField(required=True, help_text='Required. Enter a valid email address.')

    class Meta:
        model = User 
        fields = ['username', 'email', 'password', 'password2']
        