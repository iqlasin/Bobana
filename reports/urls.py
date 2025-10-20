from django.urls import path
from . import views
app_name='reports'
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('api/sales-by-day/', views.api_sales_by_day, name='api_sales_by_day'),
    path('api/area-share/', views.api_area_share, name='api_area_share'),
    path('api/promo-roi/', views.api_promo_roi, name='api_promo_roi'),
]
