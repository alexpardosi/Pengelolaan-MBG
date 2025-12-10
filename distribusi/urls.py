from django.urls import path
from . import views

app_name = 'distribusi'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('zona/', views.zona_list, name='zona_list'),
    path('distribusi/', views.distribusi_list, name='distribusi_list'),
    path('distribusi/<int:pk>/', views.distribusi_detail, name='distribusi_detail'),
    path('penerima/', views.penerima_list, name='penerima_list'),
]