from django.urls import path
from . import views

urlpatterns = [
    path('', views.summery, name='weather'),
]