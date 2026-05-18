from django.urls import path
from .views import (
    HomePage,
    register,
    login_view,
    logout_view,
    register_page,
    login_page
)

urlpatterns = [
    path("register/", register, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("", HomePage, name="home"),

    path("register-page/", register_page, name="register-page"),
    path("login-page/", login_page, name="login-page"),
]