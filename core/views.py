from django.shortcuts import render , redirect
from django.http import HttpResponse
from.models import Post
from django.views import View
from .models import Post
from django.contrib import messages
from . forms import PostUpdateform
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
        
class PostUpdate(View):
    Update_Form= PostUpdateform
    def dispatch(self, request, *args, **kwargs):
        post= Post.objects.get(pk= kwargs['post_id'])
        if not post.user.id == request.user.id:
            messages.error(request , "you can not update this post" , "danger")
        return super().dispatch(request, *args, **kwargs)

    def setup(self , request , *args, **kwargs):
        self.post_instance= Post.objects.get(id= kwargs['post-id'])
        return super().setup(request , *args , **kwargs)
    
    def get(self, request , post_id):
        post= self.post_instance
        form= self.Update_Form(instance=post)
        return render(request , 'core/update.html' , {"form":form})

    def post(self , request , post_id):
        post=self.post_instance
        form= self.Update_Form(request.POST , instance= post)
        if form.is_valid():
            form.save()
            messages.success(request , "you updated post successfully")
            return redirect ('core:post_details' , post.id , post.slug)
        else:
            messages.error(request , "invalid error")

class CreatePost(View):
    def get(self , request):
        pass

    def post(self , request):
        pass
