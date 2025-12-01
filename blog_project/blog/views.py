from django.shortcuts import render, redirect
from django.utils.text import slugify

from .models import Post
from .forms import PostForm, CommentForm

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
    form = CommentForm(request.POST or None) # or initial={"post":p.pk, 'author':'Anonymous'}
    
    
    c = {
        'post': p,
        'form': form
        }
    
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = p
        comment.save()

    return render(request, 'post_detail.html', c)

def create_post_view(request):
    
    f = PostForm(request.POST or None)
    c = {'form': f}

    if f.is_valid():
        p = f.save(commit=False)
        p.slug = slugify(p.title)
        p.save()
        return redirect('post-detail', p.pk)
    
    return render(request, 'post_create.html', c)


def edit_post_view(request, pid):
    post = Post.objects.get(pk=pid)
    f = PostForm(request.POST or None, instance=post)
    c = {'form': f, 'post':post}

    if f.is_valid():
        p = f.save(commit=False)
        p.slug = slugify(p.title)
        p.save()
        return redirect('post-detail', p.pk)
    
    return render(request, 'post_create.html', c)


def delete_post_view(request, pid):
    p = Post.objects.get(pk=pid)
    c = {'message': f"Do you want to delete: {p.title}"}
    if "confirm" in request.GET:
        p.delete()
        return redirect("post-list")
    elif "cancel" in request.GET:
        return redirect("post-list")
    
    return render(request, "action_confirm.html", c)
