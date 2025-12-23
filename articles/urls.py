# articles/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('مقالات/', views.article_list, name='article_list'),
    path('blog-details/<int:article_id>/', views.article_detail, name='blog-details'),
]