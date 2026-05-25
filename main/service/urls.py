from django.urls import path
from .views import ServicePage

urlpatterns = [
    path('services/', ServicePage, name='services'),
]