from django.urls import path
from django.views.generic import detail

from .views import *

urlpatterns = [
    path('', index, name="index"),
    path('glasses/', glasses, name="glasses"),
    path('shop/', shop, name="shop"),
    path('contact/', contact, name="contact"),
    path('about/', about, name="about"),
    path('detail/<slug:slug>', detail, name="detail"),
]