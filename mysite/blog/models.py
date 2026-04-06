from django.db import models
from django.utils import timezone
from django.conf import settings
from django.urls import reverse
from taggit.managers import TaggableManager
# Create your models here.
class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=Post.Status.PUBLISHED)

class Post(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'DF', "Draft"
        PUBLISHED = 'PB', "Published"

    title = models.CharField(max_length=100)
    content = models.TextField()
    slug =models.SlugField()
    # author=models.CharField(max_length=100)
    author=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,related_name='blog_post')
    created_at =models.DateTimeField(auto_now_add= True)
    updated_at=models.DateTimeField(auto_now=True)
    publish=models.DateTimeField(default=timezone.now)
    status=models.CharField(max_length=10, choices=Status.choices, default=Status.DRAFT)
    objects=models.Manager()
    published=PublishedManager()
    tags = TaggableManager()  # Add this line to include tags in the Post model
    class Meta:
        ordering=['-publish']

    def __str__(self):
        return self.title
    def get_absolute_url(self):
        return reverse('post_details',args=[self.id,self.publish.year,self.publish.month,self.publish.day])
   
class Comment(models.Model):
    post=models.ForeignKey(Post,on_delete=models.CASCADE,related_name='comments')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    body= models.TextField()
    created_at =models.DateTimeField(auto_now_add= True)
    updated_at=models.DateTimeField(auto_now=True)
    active=models.BooleanField(default=True)
    class Meta:
        ordering=['created_at']
    
        
        
    def __str__(self):
        return f"Comment by {self.name} on {self.post}"
    

