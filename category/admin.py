from django.contrib import admin

from category.models import Category, Product, ProductVersion

# Register your models here.

admin.site.register(Product)
admin.site.register(ProductVersion)
admin.site.register(Category)
