from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def machine_learning(request):
    return HttpResponse("<h1> Welcome to the Machine Learning page!</h1>")

def deep_learning(request):
    return HttpResponse("<h1> Welcome to the Deep Learning page!</h1>") 

def about_us(request):
    return HttpResponse("<h1> Welcome to the About Us page. I am Raju!</h1>") 