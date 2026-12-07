from django.contrib import path
from . import views

URLPATTERNS= [
    path('/home' , views.home ),
]