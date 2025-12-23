from django.contrib import admin
from .models import Product, Category, Veblug, savabeghs, VideoPost
from .models import UserProfile

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Veblug)
admin.site.register(UserProfile)
admin.site.register(savabeghs)
admin.site.register(VideoPost)