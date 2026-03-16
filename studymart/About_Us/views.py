from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def about_us(request):
    return HttpResponse("<h1>About Us Page</h1><p>Welcome to the About Us page! We are a team of passionate individuals dedicated to providing high-quality content and resources on machine learning, deep learning, and data analysis. Our mission is to empower learners and professionals in the field of artificial intelligence by sharing knowledge, insights, and practical applications. Thank you for visiting our website!</p>")