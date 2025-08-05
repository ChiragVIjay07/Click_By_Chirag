from django.shortcuts import render , redirect

# Create your views here.
from django.http import HttpResponse
from .models import *


# Create your views here.

def home(request):
    return render(request,'index.html')

def Photos(request):
    return render(request,'index.html')

def About(request):
    return render(request,'index.html')

def Testimonial(request):
    return render(request,'index.html')

def Blog(request):
    return render(request,'index.html')

def Contact(request):
    return render(request,'index.html')