from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def student_john(request):
    return HttpResponse("JOHN")

def student_doe(request):
    return HttpResponse("DOE")

def student_loren(request):
    return HttpResponse("LOREN")