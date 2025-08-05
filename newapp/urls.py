from django.contrib import admin
from django.urls import path , include
from django.contrib.auth import views as auth_views
from django.conf.urls.static import static
from django.conf import settings
from .views import *

urlpatterns = [
    path('Home',home,name='Home'),
    path('Photos',Photos,name='Photos'),
    path('About',About,name='About'),
    path('Testimonial',Testimonial,name='Testimonial'),
    path('Blog',Blog,name='Blog'),
    path('Contact',Contact,name='Contact')
]