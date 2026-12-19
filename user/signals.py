from django.db.models.signals import post_save
from django.contrib.auth.models import User
from user.models import Profile


def created_profile(sender , **kwargs):
    if kwargs['created']:
        Profile.objects.create(user=kwargs['instance'])
        
post_save.connect(receiver=created_profile , sender=User)
