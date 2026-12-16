from django.contrib import admin
from core.models import Post , Comment


@admin.register(Comment)
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    prepopulated_fields: {
        'slug':('body' ,)
        }
    

# Register your models here