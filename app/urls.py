from django.urls import path
from .views import home, create_view

urlpatterns = [
    path('',home),
    path('create/', create_view, name = "create"),
]