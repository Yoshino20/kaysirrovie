from django import forms
from .models import Student,Courses
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class Student_List(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["student_id","full_name","contact_number","email","address"]

class Courses_List(forms.ModelForm):
    class Meta:
        model = Courses
        fields = ["course_id","course_name","description","units","department"]

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text='Required. Enter a valid email address.')

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    