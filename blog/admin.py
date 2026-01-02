from django.contrib import admin

from .models import *
# Register your models here.
@admin.register(Home)
class HomeAdmin(admin.ModelAdmin):
    list_display = ('title', 'text')
    search_fields = ('title',)
    list_filter = ('title',)

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('title', 'text')
    search_fields = ('title',)
    list_filter = ('title',)

@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
    list_display = ('title', 'text')
    search_fields = ('title',)
    list_filter = ('title',)
    prepopulated_fields = {'slug': ('title','text')}

@admin.register(sharx)
class SharxAdmin(admin.ModelAdmin):
    list_display = ('title', 'text')
    search_fields = ('title',)
    list_filter = ('title',)
