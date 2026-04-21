from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('upload/', views.upload_csv, name='upload_csv'),
    path('data/', views.data_list, name='data_list'),
    path('charts/', views.charts_view, name='charts_view'),
]