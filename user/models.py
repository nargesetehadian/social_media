from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class relation(models.Model):
    from_user= models.ForeignKey(User , on_delete= models.CASCADE , related_name='from_user')
    to_user= models.ForeignKey(User , on_delete= models.CASCADE , related_name='to_user')
    created_at= models.DateTimeField(auto_now_add=True)

class Profile(models.Model):
    user= models.OneToOneField(User , on_delete= models.CASCADE , related_name= 'Uprofile')
    address= models.TextField(max_length=200 , null= True , blank=True)
    age= models.PositiveSmallIntegerField(null=True , blank=True)