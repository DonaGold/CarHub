from django.urls import path
from . import views

app_name = "purchases"
urlpatterns = [
    path("buy/<int:car_pk>/", views.buy_car, name="buy"),
    path("<int:pk>/", views.purchase_detail, name="detail"),
]
