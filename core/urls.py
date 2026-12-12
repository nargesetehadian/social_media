from django.urls import path 
from . import views

app_name= "core"

urlpatterns= [
    path('home/' , views.home , name= "home"),
    path('details/<int:post_id>/<slug:post_slug>' , views.PostDetails.as_view() , name= "post_details"),
    path('post/delete/<int:post_id>' , views.PostDelete.as_view() , name="post_delete")
]
