from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class VideoPost(models.Model):
    video_file = models.FileField(
        upload_to='videos/', 
        verbose_name="فایل ویدیو"
    )

    class Meta:
        verbose_name = "فیلم صفحه اصلی"
        verbose_name_plural = "فیلم صفحه اصلی"

    def __str__(self):
        # نمایش نام فایل به عنوان نمایشگر مدل در ادمین
        return self.video_file.name


class savabeghs(models.Model):
    image = models.ImageField(upload_to='category_images/', verbose_name="تصویر")

    class Meta:
        verbose_name = " تصویر سوابق در زیر کلمه درباره ما صفحه اصلی"
        verbose_name_plural = " تصویر سوابق در زیر کلمه درباره ما صفحه اصلی"

    def __str__(self):
        return self.image.name # استفاده از نام فایل تصویر



class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته‌بندی")
    image = models.ImageField(upload_to='category_images/', verbose_name="تصویر")

    class Meta:
        verbose_name = "شش تصویر صفحه اصلی و صفحه خدمات"
        verbose_name_plural = "شش تصویر صفحه اصلی و صفحه خدمات"

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="نام")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="دسته بندی")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="قیمت")
    discount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="قیمت با تخفیف")
    quantity = models.IntegerField(verbose_name="موجودی")
    image = models.ImageField(upload_to='product_images/',null=True, verbose_name="تصویر")
    description = models.TextField(verbose_name="توضیحات")
    
    class Meta:
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"    
 
    def __str__(self):
        return self.name
class Veblug(models.Model):
   name = models.CharField(max_length=255, verbose_name="نام") 
   image = models.ImageField(upload_to='product_images/',null=True, verbose_name="تصویر") 
   description = models.TextField(verbose_name="توضیحات")      

class Meta:
        verbose_name = "مقالات"
        verbose_name_plural = "مقالات"  
class UserProfile(models.Model):
    GENDER_CHOICES = [
        ('M', 'مرد'),
        ('F', 'زن'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True)
    age = models.IntegerField(blank=True, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    
    def __str__(self):
        return self.user.username
    

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)