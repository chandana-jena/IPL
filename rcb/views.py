from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def captain(request):
    return HttpResponse("<h1> Virat Kholi is a best cricket player </h1>")

def visecaptain(request):
    return HttpResponse("<h1> Ghumra is a vise captain of rcb </h1>")