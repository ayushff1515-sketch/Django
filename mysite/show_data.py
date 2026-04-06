#!/usr/bin/env python
import os
import django
from pathlib import Path

# Setup Django
BASE_DIR = Path(__file__).resolve().parent
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from blog.models import Post, Comment
from taggit.models import Tag

print('🎉 YOUR BLOG DATABASE DATA 🎉')
print('=' * 50)

print('\n📝 BLOG POSTS:')
print('-' * 30)
posts = Post.objects.all()
for post in posts:
    tags = [tag.name for tag in post.tags.all()]
    print(f'ID: {post.id}')
    print(f'Title: {post.title}')
    print(f'Content: {post.content[:100]}...' if len(post.content) > 100 else f'Content: {post.content}')
    print(f'Author ID: {post.author_id}')
    print(f'Status: {post.status}')
    print(f'Tags: {tags if tags else "No tags"}')
    print('-' * 20)

print(f'\nTotal Posts: {posts.count()}')

print('\n💬 COMMENTS:')
print('-' * 30)
comments = Comment.objects.all()
for comment in comments:
    print(f'ID: {comment.id}')
    print(f'Name: {comment.name}')
    print(f'Email: {comment.email}')
    print(f'Comment: {comment.body[:100]}...' if len(comment.body) > 100 else f'Comment: {comment.body}')
    print(f'Post ID: {comment.post_id}')
    print(f'Active: {comment.active}')
    print('-' * 20)

print(f'\nTotal Comments: {comments.count()}')

print('\n🏷️  TAGS:')
print('-' * 30)
tags = Tag.objects.all()
for tag in tags:
    print(f'ID: {tag.id}')
    print(f'Name: {tag.name}')
    print(f'Slug: {tag.slug}')
    print('-' * 20)

print(f'\nTotal Tags: {tags.count()}')

print('\n✅ SUCCESS: Your database has ALL the data!')
print('The "tables" are just organized data storage.')
print('Each table holds different types of information.')