from django.urls import path
from . import views

app_name = 'customers'

urlpatterns = [
    path('feedback/', views.feedback_create, name='feedback_create'),
    path('feedback/list/', views.feedback_list, name='feedback_list'),
    path('list/', views.customer_list, name='customer_list'),   # ✅ Baru
]