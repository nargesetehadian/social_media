from django.shortcuts import render , redirect
from django.views import View
from .forms import UserRegisterForm , UserLoginForm , EditProfileForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate , login , logout
from django.contrib.auth.mixins import LoginRequiredMixin
from core.models import Post
from . models import relation , Profile
# Create your views here.
class RegisterUser(View) :
    template_name= 'user/user.html'
    form_name= UserRegisterForm

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("core:home")
        return super().dispatch(request, *args, **kwargs)
    
    def get (self , request):
        form= self.form_name()
        return render(request , self.template_name , {'form':form})

    def post(self , request):
        form= self.form_name(request.POST)
        if form.is_valid():
            cd= form.cleaned_data
            user= User.objects.create_user(cd["username"] , cd["password"] , cd['email'])
            profile= 

            messages.success(request , " your registered! " , "success")
            return redirect("core:home")
        return render(request , self.template_name , {'form':form})

class LoginUser(View):
    login_form= UserLoginForm
    template_path= "user/login.html"

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("core:home")
        return super().dispatch(request, *args, **kwargs)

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

class LogoutUser(LoginRequiredMixin , View):
    login_url= "/account/login/"
    def get(self , request):
        logout(request)
        messages.success(request , "you logged out successfully")
        return redirect('core:home')

class UserProfile(View):
    def get(self , request , user_id):
        user= User.objects.get(id= user_id)
        posts= Post.objects.filter(user=user)
        return render (request , 'user/profile.html' , {"user":user  , "posts":posts})


class FollowUser(View):

    def setup(self, request, *args, **kwargs):
        self.user= User.objects.get(id= kwargs['user_id'])
        self.relations= relation.objects.filter(from_user= request.user , to_user= self.user).exists()

        return super().setup(request, *args, **kwargs)
    
    def get(self , request , user_id):
        if self.relations:
            messages.error(request , "this relation already exists!")
        else:
            relation(from_user= request.user , to_user= self.user). save()
            messages.success(request , f"you follow {self.user.name}" , "success")

class UnfollowUser(View):

    def setup(self , request , *args , **kwargs):
        self.user= User.objects.get(id= kwargs['user_id'])
        self.relations= relation.objects.filter(from_user= request.user , to_user= self.user)
        return super().setup(request , *args , **kwargs)
    
    def get(self , request , user_id):
        if self.relations.exists():
            relation.delete()
            messages.success(request , f"you unfollow {self.user}" , "success")
        else:
            messages.error(request , f"you did not followed {self.user}")


class EditProfile(LoginRequiredMixin , View):
    edit_form=EditProfileForm

    def setup(self, request, *args, **kwargs):
        self.next= request.GET.get("next")
        return super().setup(request, *args, **kwargs)
    
    def get(self ,request):
        form= self.edit_form(instance= request.user.Uprofile , initial={'email':request.user.email})
        return render(request , 'user/edit_profile.html' , {'form':form})
    
    def post(self , request):
        form= self.edit_form(request.POST , instance= request.user.Uprofile)
        if form.is_valid():
            form.save()
            request.user.email= form.cleaned_data['email']

            request.user.save()
            messages.success(request , "your profile update successfully" , "success")
        else:
            messages.error(request , "invalid" , "error")

        if self.next:
            return redirect(self.next)
        
        return redirect ("user:user_profile" , request.user.id)

