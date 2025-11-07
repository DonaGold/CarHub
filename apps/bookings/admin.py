from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "car", "customer", "start_date", "end_date", "total_price", "status")
    list_filter = ("status", "start_date")
    search_fields = ("car__title", "customer__username")
