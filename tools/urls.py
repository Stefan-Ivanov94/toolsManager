from django.urls import path
from tools import views

urlpatterns = [
    path('', views.dashboard, name='home')
]