from django.urls import path
from . import views


app_name= "user"

urlpatterns= [
    path('register/' , views.RegisterUser.as_view() , name='user_register'),
    path('login/' , views.LoginUser.as_view() , name= "user_login"),
    path('logout/' , views.LogoutUser.as_view() , name="user_logout"),
    path('profile/<int:user_id>/' , views.UserProfile.as_view() , name="user_profile"),
    path('follow/<int:user_id>/' , views.FollowUser.as_view() , name="follow"),
    path('unnfollow/<int:user_id>/' , views.UnfollowUser.as_view() , name='unfollow'),
    path('profile/<int:user_id>/edit/' , views.EditProfile.as_view() , name= 'edit_profile')
]