from django.contrib import admin
from .models import relation , Profile# Register your models here.
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin

class ProfileInline(admin.StackedInline):
    model= Profile

class ExtendedProfileInline(UserAdmin):
    inlines= [ProfileInline]


admin.site.unregister(User)
admin.site.register(User , ExtendedProfileInline)
admin.site.register(relation)