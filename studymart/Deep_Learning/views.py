from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def deep_learning(request):
    return HttpResponse("<h1>Deep Learning Page</h1><p>Welcome to the Deep Learning page!</p>")