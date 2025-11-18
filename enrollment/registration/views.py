from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def register_bsit(request):
    return HttpResponse("BSIT")

def register_bse(request):
    return HttpResponse("BSE")

def register_bsa(request):
    return HttpResponse("BSA")
