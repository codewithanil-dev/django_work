from django.shortcuts import render
from django.http import HttpResponse


def home (req):
    return HttpResponse ("This is home page ")

def about(req, username ):
    return HttpResponse ("This is about page")

def info(req, city, name, age):
    return HttpResponse ("This is info page ")

# Create your views here.
