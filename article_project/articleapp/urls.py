from django.urls import path
from . import views

app_name = 'articleapp'

urlpatterns = [
    path('', views.article_list, name='article_list'),
    path('<slug:slug>/', views.article_detail, name='detail'),
    path('<slug:slug>/share/', views.article_share, name='share'),
]
