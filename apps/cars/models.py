from django.db import models
from django.conf import settings
from django.urls import reverse

class Car(models.Model):
    SALE = "sale"
    RENT = "rent"
    TRANSACTION_CHOICES = [(SALE, "For Sale"), (RENT, "For Rent")]

    dealer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="cars")
    title = models.CharField(max_length=120)
    brand = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.PositiveIntegerField()
    fuel_type = models.CharField(max_length=50, blank=True)
    condition = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    rent_per_day = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_CHOICES, default=SALE)
    is_available = models.BooleanField(default=True)
    image = models.ImageField(upload_to="cars/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def get_absolute_url(self):
        return reverse("cars:detail", kwargs={"pk": self.pk})

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"
