from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Post(models.Model):
    user= models.ForeignKey(User , on_delete=models.CASCADE)
    body= models.TextField(max_length=400)
    slug= models.SlugField()
    created_at= models.DateTimeField(auto_now=True)
    updated_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.slug} - date: {self.created_at}"