from django.urls import path
from . import views
app_name='distribution'
urlpatterns = [
    path('areas/', views.area_list, name='area_list'),
    path('areas/create/', views.area_create, name='area_create'),
    path('areas/<int:pk>/delete/', views.area_delete, name='area_delete'),
    path('resellers/', views.reseller_list, name='reseller_list'),
    path('resellers/create/', views.reseller_create, name='reseller_create'),
    path('resellers/<int:pk>/delete/', views.reseller_delete, name='reseller_delete'),
]
