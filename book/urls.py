from django.urls import path
from .views import book,authors

urlpatterns = [
    path('', book, name='book'),

]