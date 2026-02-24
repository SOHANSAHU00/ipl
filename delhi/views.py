from django.shortcuts import render
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>AXAR PATEL IS THE CAP OF DELHI<h1>')
def vicecaptain(request):
    return HttpResponse('<h1>KL RAHUL PATEL IS THE CAP OF DELHI<h1>')
    
