from django.urls import path
from .views import dashboard, run_search, export_csv, export_excel, find_email_for_lead

urlpatterns = [
    path('dashboard/', dashboard, name='dashboard'),
    path('search/', run_search, name='run_search'),
    path('export/csv/', export_csv, name='export_csv'),
    path('export/excel/', export_excel, name='export_excel'),
    path('find-email/<int:lead_id>/', find_email_for_lead, name='find_email'),
]