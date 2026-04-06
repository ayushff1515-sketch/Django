import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
import django
django.setup()
from django.test import Client
from blog.sitemap import PostSitemap

sitemap = PostSitemap()
print('sitemap items:', list(sitemap.items())[:5])
print('location first item:', sitemap.location(sitemap.items().first() if hasattr(sitemap.items(), 'first') else sitemap.items()[0] if list(sitemap.items()) else None))

# run request via test client
c=Client()
r=c.get('/sitemap.xml')
print('status', r.status_code)
print('headers', r.items())
print('content', r.content[:500])
