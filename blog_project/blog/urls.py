"""
URL configuration for blog_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path
from .views import (list_posts_view, list_published_posts_view, search_posts_view,
                    show_post, create_post_view, edit_post_view, delete_post_view)

urlpatterns = [
    path('posts/', list_posts_view, name='post-list'),
    path('posts/pub/', list_published_posts_view, name='post-published-list'),
    path('posts/search/<str:q>/', search_posts_view, name='post-search'),
    path('show-post/<int:pid>/', show_post, name='post-detail'),
    path('create-post/', create_post_view, name='post-create'),
    path('edit-post/<int:pid>/', edit_post_view, name='post-edit'),
    path('delete-post/<int:pid>/', delete_post_view, name='post-delete'),

]
