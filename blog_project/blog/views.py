from django.shortcuts import render
from .models import Post

# Create your views here.
def list_posts_view(request):
    
    
    # get a list of posts from the database
    p = Post.objects.all()
    # print("Posts:", len(posts))
    # print("First Post", posts[0])
    c = {
        'posts': p,
        'title': 'All Posts'
         }
    return render(request, 'post_list.html', c)

def list_published_posts_view(request):
    # get a list of published posts from the da
    published_posts = Post.objects.filter(status=1)
    c = {
        'posts': published_posts,
        'title': 'Published Posts'
         }
    return render(request, 'post_list.html', c)

def search_posts_view(request, q):
    result = Post.objects.filter(title__icontains=q)
    c = {
        'posts': result,
        'title': 'Search Results'
    }
    return render(request, 'post_list.html', c)

def show_post(request, pid):
    p = Post.objects.get(pk=pid)
    c = {'post': p}
    return render(request, 'post_detail.html', c)