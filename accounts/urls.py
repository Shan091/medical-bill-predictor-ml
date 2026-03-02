from django.urls import path
from . import views

urlpatterns = [
    path('api/login/', views.login_api, name='api_login'),
    path('api/register/', views.register_api, name='api_register'),
    path('api/logout/', views.logout_api, name='api_logout'),
]
