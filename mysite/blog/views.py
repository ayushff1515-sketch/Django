
from urllib import request

from django.shortcuts import render
from .models import Post
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from django.views.generic import ListView
from django.core.mail import send_mail
from .forms import CommentForm, EmailPostForm, CreatePostForm
from taggit.models import Tag
from django.db.models import Count
# Create your views here.
def home(request):
    return render(request,"blog/base.html")
def about(request):
    return render(request,"blog/about.html")
def post_list(request,tag_slug=None):
    post = Post.published.all()
    tag=None
    if tag_slug:
        tag=get_object_or_404(Tag,slug=tag_slug)
        post=post.filter(tags__in=[tag])
    paginator=Paginator(post,3)
    page_number=request.GET.get('page', '1')
    
    try:
        posts = paginator.get_page(page_number)
    except:
        posts = paginator.get_page(1)
    return render(request,"blog/post_list.html",{'posts':posts,'tag':tag})
#def post_list(request):
    #post = Post.published.all()
   # paginator=Paginator(post,3)
    #page_number=request.GET.get('page', '1')
    
   # try:
       # posts = paginator.get_page(page_number)
   # except:
    #    posts = paginator.get_page(1)
class PostlistView(ListView):
    queryset = Post.published.all()
    context_object_name = 'posts'
    paginate_by = 3
    template_name = 'blog/post_list.html'

   # return render(request,"blog/post_list.html",{'all_post':posts})
def post_details(request,id,year,month,day):
    post=get_object_or_404(Post,id=id,publish__year=year,publish__month=month,publish__day=day)
    comments=post.comments.filter(active=True) 
    post_tags_ids = post.tags.values_list('id', flat=True)
    similar_posts = Post.published.filter(tags__in=post_tags_ids).exclude(id=post.id)
    similar_posts = similar_posts.annotate(same_tags=Count('tags')).order_by('-same_tags')[:3]

    content = {
        'post': post,
        'comments': comments,
        'similar_posts': similar_posts,
    }
    return render(request,"blog/post_details.html",content)
   

def post_share(request,post_id):
    post=get_object_or_404(Post,id=post_id,status=Post.Status.PUBLISHED)
    sent=False
    if request.method == 'POST':
        form = EmailPostForm(request.POST)
        if form.is_valid():
            cd=form.cleaned_data
            post_url=request.build_absolute_uri(post.get_absolute_url())
            subject=f"{cd['name']}({cd['email']}) recommends you read {post.title}"
            message=f"Read {post.title} at {post_url}\n\n{cd['name']}\'s comments: {cd['comments']}"
            send_mail(subject,message,'admin@gmail.com',[cd['to']])
            sent=True
    else:
        form = EmailPostForm()
    return render(request,'blog/post_share.html',{'post':post,'form':form,'sent':sent})


def post_comment(request,post_id):
    post=Post.objects.get(id=post_id,status=Post.Status.PUBLISHED)#data retrive from database
    comment = None
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment=form.save(commit=False)
            comment.post=post
            comment.save()
    else:
        form = CommentForm()
   
    return render(request,'blog/comment.html',{'post':post,'form':form,'comment':comment})
from django.utils.text import slugify
def add_post(request):
    form = CreatePostForm()
    created=False
    if request.method == 'POST':
        form = CreatePostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.slug = slugify(post.title)
            post.save()
            created=True
    else:
        form = CreatePostForm()
    return render(request,'blog/add_post.html',{'form':form,'created':created})
def delete_post(request,post_id):
    post = get_object_or_404(Post,id=post_id)
    if request.method == 'POST':
        post.delete()
        return render(request,'blog/delete.html', {'deleted': True})
    return render(request,'blog/delete.html', {'post': post})