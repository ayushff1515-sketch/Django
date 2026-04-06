from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.core.mail import send_mail
from django.http import HttpResponse
from django.urls import reverse
from .models import Article, Comment
from .forms import CommentForm, ArticleShareForm

def article_list(request):
    articles = Article.objects.all().order_by('-publish')
    paginator = Paginator(articles, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'articleapp/article_list.html', {'page_obj': page_obj})


def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug)
    comments = article.comments.all().order_by('-created')
    new_comment = None

    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.article = article
            new_comment.save()
            comment_form = CommentForm()  # empty form
    else:
        comment_form = CommentForm()

    return render(
        request,
        'articleapp/article_detail.html',
        {
            'article': article,
            'comments': comments,
            'new_comment': new_comment,
            'comment_form': comment_form
        }
    )


def article_share(request, slug):
    article = get_object_or_404(Article, slug=slug)
    sent = False

    if request.method == 'POST':
        form = ArticleShareForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            # post_id from url, slug
            article_url = request.build_absolute_uri(
                reverse('articleapp:detail', args=[article.slug])
            )
            send_mail(
                f'Subject: {cd["name"]} recommends "{article.title}"',
                f'Read "{article.title}" at {article_url}\n\n'
                f'{cd["comments"]}',
                cd['email'],
                [cd['to']],
            )
            sent = True
    else:
        form = ArticleShareForm()
    return render(request, 'articleapp/article_share.html', {'article': article, 'form': form, 'sent': sent})


