from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home_view, name='home'),
    path('adminnn/', views.signup_view, name='signup'),
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]