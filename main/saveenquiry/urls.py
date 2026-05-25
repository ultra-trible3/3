from django.urls import path
from .views import saveenquiry

urlpatterns = [
    path('saveenquiry/', saveenquiry, name='saveenquiry'),
]