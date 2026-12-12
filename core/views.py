from django.shortcuts import render , redirect
from django.http import HttpResponse
from.models import Post
from django.views import View
from .models import Post
from django.contrib import messages
# Create your views here.
def home(request):
    posts= Post.objects.all()
    return render(request , 'core/index.html' , {'posts':posts})

class PostDetails(View):
    def get(self , request , post_id , post_slug):
        post= Post.objects.get(id= post_id , slug= post_slug)
        return render (request , 'core/detail.html' , {'post':post})

class PostDelete(View):
    def get(self , request , post_id):
        post= Post.objects.get(pk=post_id)
        post.delete()
        messages.success(request , "deleted successfully" , "success")
        return  redirect("core:home")
        

