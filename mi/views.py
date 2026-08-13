from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def captain(request):
    return HttpResponse("<h1> rohit sharma is a best player </h1>")

def visecaptain(request):
    return HttpResponse("<h1> hardhik pandia is a vise captain </h1>")
