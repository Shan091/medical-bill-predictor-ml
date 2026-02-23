
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.landing_page, name="landing"),
    path("predict", views.predict_bill, name="predict"),
    path("register/", views.register_user, name="register_user"),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('dashboard/', views.user_dashboard, name='dashboard'),
    path('delete/<int:record_id>/', views.delete_prediction, name='delete'),
    path('edit/<int:record_id>/', views.edit_prediction, name='edit'),
]