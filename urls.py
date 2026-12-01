from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('cantantes/', views.cantantes, name='cantantes'),
    path('peliculas/', views.peliculas, name='peliculas'),
    path('series/', views.series, name='series'),
]