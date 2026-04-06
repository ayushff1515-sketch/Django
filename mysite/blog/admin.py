from django.contrib import admin

# Register your models here.
from . models import Post,Comment
class PostAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug':('title',)}
    list_display=['title', 'slug','publish','created_at']
    list_filter=['status','created_at']
    search_fields=['title']

admin.site.register(Post,PostAdmin)
class CommentAdmin(admin.ModelAdmin):
    list_display=['name','email','post','created_at']
    list_filter=['active','created_at']
    search_fields=['name','email','body']
admin.site.register(Comment,CommentAdmin)
