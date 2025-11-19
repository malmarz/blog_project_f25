from django.shortcuts import render, redirect, get_object_or_404
from django.utils.text import slugify

from .models import Post, Comment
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
    post = get_object_or_404(Post, pk=pid) 
    f = CommentForm(request.POST or None, initial={'post': post.pk})
    comments = post.comment_set.all().order_by('-created_on') 
    c = {'post': post, 'comments': comments, 'form': f}
    
    if f.is_valid():
        comment = f.save(commit=False)   # don’t save yet
        comment.post = post              # attach the post
        comment.save()                   # now save with post set
        return redirect('post-detail', pid=post.id)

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