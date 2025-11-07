from django import forms
from .models import Car

class CarCreateForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = [
            "title", "brand", "model", "year", "fuel_type", "condition",
            "description", "price", "rent_per_day", "transaction_type", "image"
        ]
