from django.urls import path
from . import views

urlpatterns = [
    path('home/',views.home,name='home'),
    path('about/',views.about,name='about'),
    # path('',views.PostlistView.as_view(),name='post_list'),
   
    path('',views.post_list,name='post_list'),
    path('tag/<slug:tag_slug>/',views.post_list,name='post_list_by_tag'),
    path('post/<int:id>/<int:year>/<int:month>/<int:day>',views.post_details,name='post_details'),
    path('<int:post_id>/share/',views.post_share,name='post_share'),
    path('<int:post_id>/comment/',views.post_comment,name='post_comment'),
    path('create/',views.add_post,name='add_post'),
    path('delete/<int:post_id>/',views.delete_post,name='delete_post'),
]