from django.shortcuts import render, redirect
from .models import Post

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'post_list.html', {'posts': posts})


def post_detail(request, id):
    post = Post.objects.filter(id=id).first()
    return render(request, 'post_detail.html', {'post': post})


def post_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        Post.objects.create(title=title, content=content)
        return redirect('post_list')
    
    return render(request, 'post_create.html')

 
def post_edit(request, id):
    post = Post.objects.filter(id=id).first()
    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        post.save()
        return redirect('post_detail', id=post.id)
        
    return render(request, 'post_edit.html', {'post': post})


def post_delete(request, id):
    post = Post.objects.filter(id=id).first()
    if request.method == 'POST':
        post.delete()
        return redirect('post_list')
    
    return render(request, 'post_delete.html', {'post': post})
