from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Profile

class UserRegisterForm(forms.Form):
    username= forms.CharField()
    email= forms.EmailField()
    password= forms.CharField()
    confirm_password= forms.CharField()

    def clean_email(self):
        email= self.cleaned_data['email']
        user= User.objects.filter(email=email).exists()
        if user:
            raise ValidationError("this email already exist...!")
        return email

    def clean_username(self):
        username= self.cleaned_data["username"]
        user= User.objects.filter(username=username).exists()
        if user:
            raise ValidationError("this username already exists...!")
        return username

    def clean(self):
        cd= super().clean()
        password1= cd.get('password')
        password2= cd.get("confirm_password")

        if password1 and password2 and password1 != password2 :
            raise ValidationError("invalid password!")
        return cd


class UserLoginForm(forms.Form):
    username= forms.CharField()
    password= forms.CharField()

class EditProfileForm(forms.ModelForm):
    email= forms.EmailField()
    class Meta:
        model= Profile
        fields= ('age' , 'address')