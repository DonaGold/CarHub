from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Car
from .forms import CarCreateForm
from django.core.paginator import Paginator
from django.db.models import Q

def car_list(request):
    qs = Car.objects.filter(is_available=True)
    q = request.GET.get("q")
    transaction = request.GET.get("transaction")
    min_price = request.GET.get("min_price")
    max_price = request.GET.get("max_price")

    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(brand__icontains=q) | Q(model__icontains=q))
    if transaction:
        qs = qs.filter(transaction_type=transaction)
    if min_price:
        qs = qs.filter(price__gte=min_price)
    if max_price:
        qs = qs.filter(price__lte=max_price)

    paginator = Paginator(qs, 9)
    page = request.GET.get("page")
    cars = paginator.get_page(page)
    return render(request, "cars/car_list.html", {"cars": cars})

def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, "cars/car_detail.html", {"car": car})

@login_required
def car_create(request):
    if not request.user.is_dealer:
        return redirect("cars:list")
    if request.method == "POST":
        form = CarCreateForm(request.POST, request.FILES)
        if form.is_valid():
            car = form.save(commit=False)
            car.dealer = request.user
            car.save()
            return redirect(car.get_absolute_url())
    else:
        form = CarCreateForm()
    return render(request, "cars/car_form.html", {"form": form})
