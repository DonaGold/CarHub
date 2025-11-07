from django import forms
from .models import Booking
from datetime import date

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ("start_date", "end_date")

    def clean(self):
        cleaned = super().clean()
        start = cleaned.get("start_date")
        end = cleaned.get("end_date")
        if start and end:
            if start < date.today():
                self.add_error("start_date", "Start date cannot be in the past.")
            if end < start:
                self.add_error("end_date", "End date must be after start date.")
        return cleaned
