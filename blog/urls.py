"""
URL configuration for blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from posts.views import about, hello_world, me, get_posts
from users.views import LoginUserView, LogoutUserView, RegisterUserView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", hello_world, name="home"),
    path("about/", about, name="about"),
     path("test/", me, name="test"),
    path("posts/", get_posts, name="posts"),
]

from django.contrib import admin
from django.urls import path

from posts.views import (
    CreatePostView,
    PostDeleteView,
    PostDetailView,
    PostEditView,
    PostListView,
    about,
    home,
    me,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("test/", me, name="test"),
    path("posts/", PostListView.as_view(), name="posts"),
    path("post/<int:pk>/detail/", PostDetailView.as_view(), name="post_detail"),
    path("post/create/", CreatePostView.as_view(), name="post_create"),
    path("users/register/", RegisterUserView.as_view(), name="register"),
    path("users/login/", LoginUserView.as_view(), name="login"),
    path("users/logout", LogoutUserView.as_view(), name="logout"),
    path("post/<int:pk>/edit/", PostEditView.as_view(), name="edit_post"),
    path("post/<int:pk>/delete", PostDeleteView.as_view(), name="delete_post"),
]