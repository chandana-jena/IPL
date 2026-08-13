from django.shortcuts import render

from django.http import HttpResponse
# Create your views here.

def captain(request):
    return HttpResponse("<h1>Ms Dhoni is a best caption of indian Cricket Team </h1>")

def viseCaptin(request):
    return HttpResponse("<h1>someone is vise caption of csk team </h1>")