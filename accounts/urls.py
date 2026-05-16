from django.urls import path
from .views import register, login_view, logout_view, register_page, login_page

urlpatterns = [
    path("register/", register),
    path("login/", login_view),
    path("logout/", logout_view),

    path("register-page/", register_page),
    path("login-page/", login_page),
]