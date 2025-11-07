from django.urls import path
from . import views

app_name = "bookings"
urlpatterns = [
    path("create/<int:car_pk>/", views.create_booking, name="create"),
    path("<int:pk>/", views.booking_detail, name="detail"),
    path("dealer/", views.dealer_manage_bookings, name="dealer_list"),
    path("<int:pk>/status/<str:status>/", views.change_booking_status, name="change_status"),
]
