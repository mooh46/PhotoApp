from django.core import paginator
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect
from django.views.defaults import permission_denied
from .forms import *
from .models import *
from django.urls import reverse
from django.contrib.auth import login, logout,authenticate
from django.contrib.auth.decorators import login_required
from  django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from django.core.exceptions import PermissionDenied

@login_required
def post(request,post_id):
    pst = get_object_or_404(Post, pk=post_id)
    form = CommentForm()
    post_comments = pst.comment.all()
    return render(request,'photoApp/post.html', {
        'pst':pst,
        'form':form,
        'post_comments':post_comments,

                   })

def comments(request,post_id):
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            postt = get_object_or_404(Post, pk=post_id)
            comment = form.cleaned_data['comment']
            placed =  Comments(comment=comment, commenter=request.user, poster=postt)
            placed.save()
    return HttpResponseRedirect(reverse("post", args=[post_id]))



@login_required
def feed(request):
    posts = Post.objects.all().order_by('-date_posted')
    paginata =  Paginator(posts, 2)
    #request.GET gives us access to the url parameters and get, gets us the value of associated with page
    # then get_page takes that number and gets the value associated with that page
    #this gives us a page object with the number
    page_obj = paginata.get_page(request.GET.get('page'))
    #from this Paginator object called paginata we use get_page which creates a Page object
    return render(request,'photoApp/feed.html',{'page_obj':page_obj})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            #create_user hashes our password before storing it
            user  =  User.objects.create_user(username=form.cleaned_data['email'], password=form.cleaned_data['password'])
            login(request,user)
            return HttpResponseRedirect(reverse('feed'))
    else:
        form = RegisterForm()
    return  render(request,'photoApp/Register.html',{'form':form})

def log_in(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(request ,username=form.cleaned_data['email'], password=form.cleaned_data['password'])
            if user is not None:
                #web has no memory between requests
                #when this runs django gives the  user a session id which is used to identify a row in a table in the database called django_session
                # which  has the user's userid so this session id is stored in a cookie in the browser
                # so the browser uses that id to get the user id which is then used to get a users details in users table
                login(request,user)
                return HttpResponseRedirect(reverse('feed'))
            form.add_error(None, "Invalid username and/or password.")
    else:
        form = LoginForm()
    return render(request,'photoApp/Login.html', {'form':form})


def log_out(request):
    logout(request)
    return HttpResponseRedirect(reverse("login"))

@login_required
def new_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST,request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return HttpResponseRedirect(reverse("feed"))

    else:
        form = PostForm()
    return render(request,'photoApp/new_post.html',{'form':form})


def profile(request,user_id):
    #a profile needs the username and the post right
    profile_user =  get_object_or_404(User,pk = user_id)
    posts = profile_user.posts.all().order_by('-date_posted')

    return render(request,"photoApp/profile.html",{
        "profile_user":profile_user,
        "posts":posts,
    })




@login_required
@require_POST
def delete_view(request,pst_id):
    pos_t = get_object_or_404(Post, pk=pst_id)
    if request.user != pos_t.author:
        raise permission_denied
    pos_t.picture.delete(save=False)
    pos_t.delete()
    return HttpResponseRedirect(reverse("feed"))


@login_required
@require_POST
def bookmark(request,pst_id):
    book_post =  get_object_or_404(Post, pk=pst_id)
    if request.user in book_post.bookmarker.all():
        user = request.user
        book_post.bookmarker.remove(user)
    else:
        book_post.bookmarker.add(request.user)
    return HttpResponseRedirect(reverse("bookmarked_posts"))


@login_required
def bookmark_page(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    bookmarks = request.user.bookmarks.all()
    return  render(request,"photoApp/boomarks.html",{
        'bookmarks':bookmarks,
        'user':user,
    })


@login_required
@require_POST
def like(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', reverse('feed')))



@login_required
@require_POST
def toggle_follow(request, user_id):
    target = get_object_or_404(User, id=user_id)
    if target != request.user:
        if target in request.user.following.all():
            request.user.following.remove(target)
        else:
            request.user.following.add(target)
    return HttpResponseRedirect(reverse('profile', args=[user_id]))

