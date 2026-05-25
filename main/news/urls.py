from django.urls import path
from .views import News_page  

urlpatterns = [
    path('news/', News_page, name='news'),
]