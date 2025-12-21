from django.urls import path
from . import views

urlpatterns = [
    path('', views.send_fruits, name='send_fruits'),
    path('info/', views.info, name='info'),
]