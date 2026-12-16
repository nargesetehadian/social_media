from django.shortcuts import render , redirect , get_object_or_404 
from django.http import HttpResponse 
from.models import Post
from django.views import View
from .models import Post
from django.contrib import messages
from . forms import PostUpdateform ,  CreatePostForm , CommentCreateForm
from django.utils.text import slugify
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
def home(request):
    posts= Post.objects.all()
    return render(request , 'core/index.html' , {'posts':posts})

class PostDetails(View):

    def setup(self, request, *args, **kwargs):
        self.post_instance= get_object_or_404(Post , id= kwargs['post_id'] , slug= kwargs['post_slug'])
        return super().setup(request, *args, **kwargs)
    
    form_instance= CommentCreateForm

    def get(self , request , *args , **kwargs):
        post= self.post_instance
        comments= post.Pcomment.filter(is_reply=False)
        form= self.form_instance()
        return render (request , 'core/detail.html' , {'post':post , 'comments':comments , 'form':form})

    def get_absolute_url(self):
        return reverse('post_details' , kwargs={'slug':self.slug , 'id':self.id})

    @method_decorator(login_required)
    def post(self , request , *args , **kwargs):
        form= self.form_instance(request.POST)
        if form.is_valid():
            save_form= form.save(commit=False)
            save_form.user= request.user
            save_form.post= self.post_instance
            save_form.save()

            messages.success(request , "created your comment")
            return redirect('core:post_details' , self.post_instance.id , self.post_instance.slug)
        else:
            messages.error(request , 'invalid')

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
    CreateForm= CreatePostForm

    def get(self , request):
        form= self.CreateForm()
        return render(request , 'core/create.html' , {'form':form})


    def post(self , request):
        form= self.CreateForm(request.POST)
        if form.is_valid():
            new_post= form.save(commit=False)
            new_post.user= request.user
            new_post.slug= slugify(form.cleaned_data['body'][:30])
            new_post.save()
            messages.success(request , "create post successfully" , "success")
            return redirect('core:post_details' , new_post.id , new_post.slug)
        else:
            messages.error(request , "invalid")


