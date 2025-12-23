# articles/admin.py

from django.contrib import admin
from .models import Article

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'image')  # ستون‌هایی که در لیست نمایش داده شوند
    search_fields = ('title',)  # قابلیت جستجو بر اساس عنوان مقاله
    list_filter = ('title',)  # فیلتر کردن بر اساس عنوان مقاله
    list_per_page = 10  # تعداد مقالات در هر صفحه لیست ادمین

