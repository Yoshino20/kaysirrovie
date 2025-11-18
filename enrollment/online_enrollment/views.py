from django.shortcuts import render, redirect
from .models import Student,Courses
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import RegistrationForm, Student_List
# Create your views here.
from django.http import HttpResponse

def student_list(request):
    students = Student.objects.all()
    if request.method == 'POST':
        form = student_list(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'Student.html')
    else:
        form = Student_List()    
    return render(request, 'Student.html', {'form': form , 'students': students}, )

def register_user(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful." )
            return redirect("login_user")
        else:
            messages.error(request, "Unsuccessful registration. Invalid information.")
    else:
        form = RegistrationForm()
    return render (request, "register.html", {"form":form})

def login_user(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"You are now logged in as {username}.")
                return redirect("student_list")
            else:
                messages.error(request,"Invalid username or password.")
        else:
            messages.error(request,"Invalid username or password.")
    form = AuthenticationForm()
    return render(request, "login.html", {"form":form})



