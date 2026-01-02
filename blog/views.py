from tkinter import Menu

from django.shortcuts import render
from .models import *
# Create your views here.

def index(request):
    maxsulot = Shop.objects.all()
    haqida = About.objects.all()
    menu = Home.objects.all()
    Sharx = sharx.objects.all()
    malumot = {
        'maxsulot': maxsulot,
        'haqida': haqida,
        'menu': menu,
        'sharx': Sharx
    }
    return render(request, 'sahifalar/index.html', context=malumot)

def about(request):
    return render(request, 'sahifalar/about.html')

def contact(request):
    return render(request, 'sahifalar/contact.html')

def shop(request):
    return render(request, 'sahifalar/shop.html')

def glasses(request):
    return render(request, 'sahifalar/glasses.html')

def detail(request, slug):
    maxsulot = Shop.objects.get(slug=slug)
    return render(request, 'detail.html', {'product': maxsulot})