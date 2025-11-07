from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ("username", "email", "is_dealer", "is_staff", "is_active")
    fieldsets = UserAdmin.fieldsets + (
        ("Additional", {"fields": ("is_dealer", "phone", "company_name")}),
    )
