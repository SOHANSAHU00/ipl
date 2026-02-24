from django.shortcuts import render

from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1>VIJAY MALLIYA IS THE CAPTAIN OF RCB<h1>')
def vicecaptain(request):
    return HttpResponse('<h1>LOLIPOP IS THE VICE-CAPTAIN OF MI<h1>')
