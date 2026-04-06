from django import template
from blog.models import Post
from django.db.models import Count
import markdown
from django.utils.safestring import mark_safe
#add custom tag to get total number of posts in a month
register = template.Library()
@register.simple_tag
def total_Posts(months):
    return Post.objects.filter(publish__month=months).count()
@register.inclusion_tag('blog/latest_posts.html')
def show_latest_posts(count=4):
    latest_posts = Post.published.order_by('-publish')[:count]#total post published in ascending oreder
    return {'latest_posts': latest_posts}
@register.inclusion_tag('blog/oldest_posts.html')
def show_oldest_posts(count=3):
    oldest_posts = Post.published.order_by('publish')[:count]#total post published in descending oreder
    return{'oldest_posts': oldest_posts}
@register.simple_tag
def most_commented_posts(count=4):
    #annotate the total number of comments for each post and order by the number of comments
     

    return Post.published.annotate(total_comments=Count('comments')).order_by('-total_comments')[:count]
@register.simple_tag
def post_only_two_comments():
    return Post.published.annotate(total_comments=Count('comments')).filter(total_comments=2)
@register.filter(name='markdown')
def markdown_format(text):
    return mark_safe(markdown.markdown(text))
