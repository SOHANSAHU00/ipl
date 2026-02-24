from django.shortcuts import render
from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1>AMBATI RAYDU IS THE CAPTAIN OF MI<h1>')

def vicecaptain(request):
    return HttpResponse('<h1>DEEPAK HOODA IS THE VICE-CAPTAIN OF MI<h1>')
