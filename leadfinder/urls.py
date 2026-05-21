
from django.contrib import admin
from django.urls import path, include
from accounts.views import HomePage

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/accounts/', include('accounts.urls')),
    path('leads/', include('leads.urls')),
    path('', HomePage, name='home'),
]