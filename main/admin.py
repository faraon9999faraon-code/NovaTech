from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {
        'slug': ('name',)
    }


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'brand',
        'category',
        'price',
        'stock',
        'is_available',
    )

    list_filter = (
        'category',
        'brand',
        'is_available',
    )

    search_fields = (
        'name',
        'brand',
    )

    prepopulated_fields = {
        'slug': ('name',)
    }