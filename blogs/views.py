from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def index(request):
    """Public home page: all posts in chronological order."""
    posts = Post.objects.select_related("owner").order_by("date_added")
    return render(request, "blogs/index.html", {"posts": posts})


def about(request):
    return render(request, "blogs/about.html")


def post_detail(request, post_id):
    post = get_object_or_404(Post.objects.select_related("owner"), id=post_id)
    return render(request, "blogs/post_detail.html", {"post": post})


@login_required
def my_posts(request):
    posts = Post.objects.filter(owner=request.user).order_by("date_added")
    return render(request, "blogs/my_posts.html", {"posts": posts})


@login_required
def new_post(request):
    if request.method != "POST":
        form = PostForm()
    else:
        form = PostForm(data=request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            messages.success(request, "文章已发布。")
            return redirect("blogs:post_detail", post_id=post.id)

    return render(request, "blogs/post_form.html", {"form": form, "page_title": "写新文章"})


@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if post.owner != request.user:
        raise Http404("不能编辑其他用户创建的文章")

    if request.method != "POST":
        form = PostForm(instance=post)
    else:
        form = PostForm(instance=post, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "文章已更新。")
            return redirect("blogs:post_detail", post_id=post.id)

    return render(
        request,
        "blogs/post_form.html",
        {"form": form, "page_title": "编辑文章", "post": post},
    )