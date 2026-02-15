from django.shortcuts import render
from django.http import HttpResponse

def ww(request):
    return HttpResponse("Welcome to the app3")
