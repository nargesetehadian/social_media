from django.contrib import admin
from django.urls import path , include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , include('core.urls' , namespace= "core") , name= "core" ),
    path('account/' , include( 'user.urls' , namespace="user" ) , name="account" ),
    
]
