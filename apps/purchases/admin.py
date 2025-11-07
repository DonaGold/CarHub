from django.contrib import admin
from .models import Purchase

@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ("id", "car", "buyer", "price", "purchase_date")
    search_fields = ("car__title", "buyer__username")
