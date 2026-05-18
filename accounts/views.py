from unittest import loader

from django.contrib.auth.models import User
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.template import loader


def HomePage(request):
    template = loader.get_template('Home.html')
    return HttpResponse(template.render())

@csrf_exempt
def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not username or not password:
            return redirect("/api/accounts/register-page/")

        User.objects.create_user(username=username, password=password)

        # ✅ AFTER REGISTER → GO TO LOGIN PAGE
        return redirect("/api/accounts/login-page/")


@csrf_exempt
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # ✅ AFTER LOGIN → GO TO DASHBOARD
            return redirect("/leads/dashboard/")
        else:
            return redirect("/api/accounts/login-page/")

@csrf_exempt
def logout_view(request):
    logout(request)
    return JsonResponse({"message": "Logged out"})

def register_page(request):
    return render(request, "accounts/register.html")

def login_page(request):
    return render(request, "accounts/login.html")

def dashboard_page(request):
    return render(request, "dashboard.html")