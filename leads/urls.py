from django.urls import path
from .views import dashboard, search_page, search_results

urlpatterns = [
    path("dashboard/", dashboard),
    path("search/", search_page),
    path("results/", search_results),
]