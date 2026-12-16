from django.db import models
from django.contrib.auth.models import User
from django.db.models import Count

# Create your models here.
class Post(models.Model):
    user= models.ForeignKey(User , on_delete=models.CASCADE)
    body= models.TextField(max_length=400)
    slug= models.SlugField()
    created_at= models.DateTimeField(auto_now=True)
    updated_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.slug} - date: {self.created_at}"


class Comment(models.Model):
    user= models.ForeignKey(User , on_delete= models.CASCADE , related_name= 'Ucomment')
    post=  models.ForeignKey(Post , on_delete= models.CASCADE , related_name= 'Pcomment')
    body= models.TextField(max_length=500)
    created_at= models.DateTimeField(auto_now_add=True)
    reply= models.ForeignKey('self' , on_delete= models.CASCADE , related_name= 'Rcomment' , blank=True , null=True)
    is_reply= models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user} | {self.post}"


class Vote(models.Model):
    user= models.ForeignKey(User , on_delete= models.CASCADE , related_name='uvote')
    post= models.ForeignKey(Post , on_delete= models.Case , related_name='pvote')

    def __str__(self):
        return f"{self.user} liked {self.post.slug}"