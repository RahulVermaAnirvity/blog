from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("hey hii this is my first endpoint")
def about(request):
    return HttpResponse("hey this is about page")