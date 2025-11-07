from django.contrib import admin
from .models import Car

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("title", "brand", "model", "year", "transaction_type", "price", "is_available", "dealer")
    list_filter = ("transaction_type", "brand", "is_available")
    search_fields = ("title", "brand", "model", "dealer__username")
