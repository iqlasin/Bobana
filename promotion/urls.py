from django.urls import path
from . import views
app_name='promotion'
urlpatterns = [
    path('', views.promotion_list, name='promotion_list'),
    path('create/', views.promotion_create, name='promotion_create'),
    path('<int:pk>/delete/', views.promotion_delete, name='promotion_delete'),
    path('events/', views.event_list, name='event_list'),
    path('events/create/', views.event_create, name='event_create'),
]
