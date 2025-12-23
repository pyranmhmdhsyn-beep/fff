from django.urls import path
from .views import *


urlpatterns = [
    path('about/',about, name='about'), path('contact/',contact, name='contact'), path('',index, name='index'), path('services/',services, name='services'), path('get_a_quote/',get_a_quote, name='get_a_quote'),  path('signup/',signup, name='signup'),
]
