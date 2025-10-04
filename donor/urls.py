from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('donate/', views.donate_blood, name='donate_blood'),
    path('request/', views.request_blood, name='request_blood'),
    path('update-status/<str:model_name>/<int:obj_id>/', views.update_status, name='update_status'),
    path('login/', views.login_view, name='login'), 
]
