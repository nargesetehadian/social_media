from django.shortcuts import render
from django.views import View
from .forms import UserRegisterForm

# Create your views here.
class RegisterUser(View) :
    def get (self , request):
        form= UserRegisterForm()
        return render(request , 'user/user.html' , {'form':form})

    def post(self , request):
        pass
