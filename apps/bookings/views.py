from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from apps.cars.models import Car
from .forms import BookingForm
from .models import Booking
from django.contrib import messages

@login_required
def create_booking(request, car_pk):
    car = get_object_or_404(Car, pk=car_pk)
    if car.transaction_type != Car.RENT:
        messages.error(request, "Car is not available for rent.")
        return redirect(car.get_absolute_url())

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.car = car
            booking.customer = request.user
            days = (booking.end_date - booking.start_date).days
            if days <= 0:
                messages.error(request, "Please select a valid period.")
                return redirect(car.get_absolute_url())
            booking.total_price = days * float(car.rent_per_day)
            booking.save()
            messages.success(request, "Booking created. Waiting dealer confirmation.")
            return redirect("bookings:detail", pk=booking.pk)
    else:
        form = BookingForm()
    return render(request, "bookings/create_booking.html", {"form": form, "car": car})

@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if booking.customer != request.user and not request.user.is_staff and booking.car.dealer != request.user:
        messages.error(request, "You don't have permission to view this booking.")
        return redirect("home")
    return render(request, "bookings/booking_detail.html", {"booking": booking})

@login_required
def dealer_manage_bookings(request):
    if not request.user.is_dealer:
        return redirect("home")
    bookings = Booking.objects.filter(car__dealer=request.user).order_by("-created_at")
    return render(request, "bookings/dealer_bookings.html", {"bookings": bookings})

@login_required
def change_booking_status(request, pk, status):
    booking = get_object_or_404(Booking, pk=pk)
    if booking.car.dealer != request.user:
        messages.error(request, "Permission denied.")
        return redirect("home")
    if status not in dict(Booking.STATUS_CHOICES):
        messages.error(request, "Invalid status.")
        return redirect("bookings:detail", pk=pk)
    booking.status = status
    booking.save()
    messages.success(request, "Booking status updated.")
    return redirect("bookings:detail", pk=pk)
