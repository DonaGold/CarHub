from django.db import models
from django.conf import settings
from apps.cars.models import Car

class Purchase(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name="purchases")
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="purchases")
    price = models.DecimalField(max_digits=12, decimal_places=2)
    purchase_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Purchase {self.pk} - {self.car} by {self.buyer}"
