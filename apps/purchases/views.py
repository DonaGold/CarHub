from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from apps.cars.models import Car
from .models import Purchase
from django.contrib import messages
from decimal import Decimal

@login_required
def buy_car(request, car_pk):
    car = get_object_or_404(Car, pk=car_pk)
    if car.transaction_type != Car.SALE or not car.is_available:
        messages.error(request, "Car is not available for purchase.")
        return redirect(car.get_absolute_url())

    if request.method == "POST":
        price = car.price or Decimal("0.00")
        purchase = Purchase.objects.create(car=car, buyer=request.user, price=price)
        car.is_available = False
        car.save()
        messages.success(request, "Purchase successful. Contact dealer to finalize transfer.")
        return redirect("purchases:detail", pk=purchase.pk)

    return render(request, "purchases/confirm_purchase.html", {"car": car})

@login_required
def purchase_detail(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    if purchase.buyer != request.user and not request.user.is_staff:
        messages.error(request, "Permission denied.")
        return redirect("home")
    return render(request, "purchases/purchase_detail.html", {"purchase": purchase})
