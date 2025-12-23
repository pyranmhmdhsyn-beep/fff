from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان")
    description = models.TextField(verbose_name="توضیحات")
    image = models.ImageField(upload_to='articles/images/', verbose_name="تصویر", null=True, blank=True)
    author_name = models.CharField(max_length=100, verbose_name="نام نویسنده")
    author_image = models.ImageField(upload_to='authors/', null=True, blank=True, verbose_name="عکس نویسنده")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ و ساعت بارگذاری")

    def __str__(self):
        return self.title
