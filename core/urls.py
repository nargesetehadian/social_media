from django.urls import path 
from . import views

app_name= "core"

urlpatterns= [
    path('home/' , views.home.as_view() , name= "home"),
    path('about/' , views.AboutUs.as_view() , name= "about_us"),
    path('contact/' , views.ContactUs.as_view() , name= "contact_us"),
    path('details/<int:post_id>/<slug:post_slug>' , views.PostDetails.as_view() , name= "post_details"),
    path('post/delete/<int:post_id>' , views.PostDelete.as_view() , name="post_delete"),
    path('post/update/<int:post_id>' , views.PostUpdate.as_view() , name= "post_update"),
    path('post/create/' , views.CreatePost.as_view() , name='create_post'),
    path('post/<int:post_id>/<comment_id>/' , views.AddReply.as_view() , name='add_reply'),
    path('like/<int:post_id>' , views.PostLike.as_view() , name="post_like")
]
