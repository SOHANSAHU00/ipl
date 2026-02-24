from django.shortcuts import render
from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1>AMBANI IS THE CAPTAIN OF MI<h1>')
def vicecaptain(request):
    return HttpResponse('<h1>UMPIRE IS THE VICE-CAPTAIN OF MI<h1>')
