# articles/views.py

from django.shortcuts import render, get_object_or_404
from .models import Article

# ویوی نمایش لیست مقالات (صفحه اصلی)
def article_list(request):
    articles = Article.objects.all()
    return render(request, 'articles/index.html', {'articles': articles})

# ویوی نمایش جزئیات یک مقاله
def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'articles/blog-details.html', {'article': article})