from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import render

def home(request):
    # optionally show latest cars
    from apps.cars.models import Car
    cars = Car.objects.filter(is_available=True)[:6] if 'apps.cars' in __import__('sys').modules else []
    return render(request, "home.html", {"cars": cars})

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("users/", include("apps.users.urls", namespace="users")),
    path("cars/", include("apps.cars.urls", namespace="cars")),
    path("bookings/", include("apps.bookings.urls", namespace="bookings")),
    path("purchases/", include("apps.purchases.urls", namespace="purchases")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
