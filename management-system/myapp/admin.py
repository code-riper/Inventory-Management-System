from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Category, Product, Supplier

class CustomUserAdmin(UserAdmin):
    model=User


admin.site.register(User, CustomUserAdmin)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Supplier)