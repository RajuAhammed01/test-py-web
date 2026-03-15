from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def blog_list(request):
    return HttpResponse("<h1> Welcome to the Blog List page!</h1>")