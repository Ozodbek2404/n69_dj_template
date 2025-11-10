from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from configapp.views import *

urlpatterns = [
    path('', index, name='index'),
    path('about/', about, name='about'),
    path('company/', company, name='company'),
    path('contact/', contact, name='contact'),
    path('design/', design, name='design'),
    path('news/', news, name='news'),
]
