from django.urls import path
from . import views
urlpatterns = [
    path('',views.machine_learning),
    path('',views.deep_learning),
    path('',views.about_us),
]