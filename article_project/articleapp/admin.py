from django.contrib import admin

from .models import Article, Comment

admin.site.register(Article)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'article', 'created', 'updated']
    list_filter = ['created', 'updated']
    search_fields = ['name', 'email', 'body']
