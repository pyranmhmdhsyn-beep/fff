from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from .models import UserProfile

# Create your views here.
def about(request): 
           
     # انتخاب دو دسته‌بندی خاص
     try:
         all_VideoPost = VideoPost.objects.all() 
         VideoPost_one = all_VideoPost[0]
         all_savabeghs = savabeghs.objects.all()
         savabeghs_one = all_savabeghs[0] # اولین دسته
         all_categories = Category.objects.all()
     except IndexError:
         VideoPost_one = None
         savabeghs_one = None
         # در صورتی که کمتر از دو دسته‌بندی وجود داشته باشد

     context = {
         'sav_one': savabeghs_one,  
         'vid_one': VideoPost_one, 
     }
     
     return render(request, 'about.html', context)

def contact(request): 
     return render(request, 'contact.html')

from django.shortcuts import render
# مطمئن شوید که مدل Category را ایمپورت کرده‌اید.
# from .models import Category 

def index(request):
     # Product ها را برای استفاده‌های دیگر نگه می‌داریم
     products = Product.objects.all()  
     # انتخاب دو دسته‌بندی خاص
     try:
         all_VideoPost = VideoPost.objects.all() 
         VideoPost_one = all_VideoPost[0]
         all_savabeghs = savabeghs.objects.all()
         savabeghs_one = all_savabeghs[0] # اولین دسته
         all_categories = Category.objects.all()
         category_one = all_categories[0] # اولین دسته
         category_two = all_categories[1] # دومین دسته
         category_three = all_categories[2]
         category_four = all_categories[3]
         category_five = all_categories[4]
         category_six = all_categories[5]
     except IndexError:
         VideoPost_one = None
         savabeghs_one = None
         # در صورتی که کمتر از دو دسته‌بندی وجود داشته باشد
         category_one = None
         category_two = None
         category_three = None
         category_four = None
         category_five = None
         category_six = None

     context = {
         'product_list': products,
         'cat_one': category_one,  # ارسال دسته اول
         'cat_two': category_two ,  # ارسال دسته دوم
         'cat_three': category_three,
         'cat_four': category_four,
         'cat_five': category_five,
         'cat_six': category_six,
         'sav_one': savabeghs_one,  
         'vid_one': VideoPost_one, 
     }
     
     return render(request, 'index.html', context)

def services(request):
     # Product ها را برای استفاده‌های دیگر نگه می‌داریم
     products = Product.objects.all()  
     # انتخاب دو دسته‌بندی خاص
     try:
         all_categories = Category.objects.all()
         category_one = all_categories[0] # اولین دسته
         category_two = all_categories[1] # دومین دسته
         category_three = all_categories[2]
         category_four = all_categories[3]
         category_five = all_categories[4]
         category_six = all_categories[5]
     except IndexError:
         # در صورتی که کمتر از دو دسته‌بندی وجود داشته باشد
         category_one = None
         category_two = None
         category_three = None
         category_four = None
         category_five = None
         category_six = None

     context = {
         'product_list': products,
         'cat_one': category_one,  # ارسال دسته اول
         'cat_two': category_two ,  # ارسال دسته دوم
         'cat_three': category_three,
         'cat_four': category_four,
         'cat_five': category_five,
         'cat_six': category_six,
     }
     
     return render(request, 'services.html', context)

def get_a_quote(request):
     return render(request, 'get_a_quote.html')


def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.email = form.cleaned_data.get('email')
            user.save()
            profile = user.userprofile
            profile.phone = form.cleaned_data.get('phone')
            profile.age = form.cleaned_data.get('age')
            profile.gender = form.cleaned_data.get('gender')
            profile.save()
            login(request, user)
            return redirect('index')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

    
      