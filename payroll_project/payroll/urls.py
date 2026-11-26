from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('payroll/register/', views.payroll_register, name='payroll_register'),
    path('payroll/list/', views.payroll_list, name='payroll_list'),
    path('contact/', views.contact, name='contact'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
