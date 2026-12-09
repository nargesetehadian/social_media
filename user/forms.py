from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class UserRegisterForm(forms.Form):
    username= forms.CharField()
    email= forms.EmailField()
    password= forms.CharField()

    def clean_email(self):
        email= self.cleaned_data['email']
        user= User.objects.filter(email=email)
        if user:
            raise ValidationError("this email already exist...!")
        return email
