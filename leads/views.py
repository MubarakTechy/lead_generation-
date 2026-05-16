from django.shortcuts import render
from .models import Business
# Create your views here.


def dashboard(request):
    return render(request, "dashboard.html")

# def search_page(request):
#     results = []

#     if request.method == "GET":
#         city = request.GET.get("city")
#         category = request.GET.get("category")

#         if city and category:
#             results = Business.objects.filter(
#                 city__icontains=city,
#                 category__icontains=category
#             )

#     return render(request, "leads/search.html", {
#         "results": results
#     })

def search_page(request):
    return render(request, "leads/search.html")



def search_results(request):
    city = request.GET.get("city")
    category = request.GET.get("category")

    results = Business.objects.all()

    if city:
        results = results.filter(city__icontains=city)

    if category:
        results = results.filter(category__icontains=category)

    return render(request, "leads/results.html", {
        "results": results
    })