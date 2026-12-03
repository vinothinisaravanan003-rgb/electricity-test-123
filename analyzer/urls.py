
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.appliance_list, name='appliance_list'),
    path('<int:id>/edit/', views.edit_appliance, name='edit_appliance'),
    path('<int:id>/delete/', views.delete_appliance, name='delete_appliance'),
    path('monthly-report/', views.monthly_report, name='monthly_report'),
    path('download-pdf/', views.download_monthly_pdf, name='download_monthly_pdf'),
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(
        template_name='analyzer/login.html'
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path(
        'record-monthly-usage/',
        views.record_monthly_usage,
        name='record_monthly_usage'
    ),
    path('predict-usage/', views.predict_usage, name='predict_usage'),
    path('database/', views.database_view, name='database_view'),
    path('export/<str:record_type>/',views.export_database_csv,name='export_database_csv'
),
path(
    'export-excel/<str:record_type>/',
    views.export_database_excel,
    name='export_database_excel'
),
]
