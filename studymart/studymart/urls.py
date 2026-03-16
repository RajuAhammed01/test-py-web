"""
URL configuration for studymart project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django import views
from django.contrib import admin
from django.urls import path
from Machine_Learning import views
from Blogs import views as blog_views
from Data_Analysis import views as DA
from Deep_Learning import views as DL
from About_Us import views as about_views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.machine_learning),
    path('deep_learning/',DL.deep_learning),
    path('about_us/',about_views.about_us),
    path('blogs/',blog_views.blog_list),
    path('Data_Analysis/',DA.data_analysis),
    
]
