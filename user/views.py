from django.shortcuts import render , redirect
from django.views import View
from .forms import UserRegisterForm , UserLoginForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate , login
# Create your views here.
class RegisterUser(View) :
    template_name= 'user/user.html'
    form_name= UserRegisterForm
    def get (self , request):
        form= self.form_name()
        return render(request , self.template_name , {'form':form})

    def post(self , request):
        form= self.form_name(request.POST)
        if form.is_valid():
            cd= form.cleaned_data
            User.objects.create_user(cd["username"] , cd["password"] , cd['email'])
            messages.success(request , " your registered! " , "success")
            return redirect("core:home")
        return render(request , self.template_name , {'form':form})

class LoginUser(View):
    login_form= UserLoginForm
    template_path= "user/login.html"

    def get(self ,  request):
        form= self.login_form()
        return render (request , self.template_path , {"form":form})

    def post(self , request):
        form= self.login_form(request.POST)
        if form.is_valid():
            cd= form.cleaned_data
            user= authenticate(request , username=cd['username'] , password= cd["password"])
            if user is not None:
                login(request,user)
                messages.success(request , "welcome")
            messages.error(request , "username or password is wrong")
        return render(request , self.template_path , {"form":form})
            