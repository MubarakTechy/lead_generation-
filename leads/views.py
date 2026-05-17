import csv
import openpyxl
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from .models import Business
from scraper.google_maps import SerpScraper


def dashboard(request):
    # All unique past searches
    search_history = Business.objects.values_list(
        'search_query', flat=True
    ).distinct().exclude(search_query__isnull=True).exclude(search_query="")

    # Active search filter
    active_query = request.GET.get("q")
    only_no_website = request.GET.get("no_website")

    if active_query:
        businesses = Business.objects.filter(
            search_query=active_query
    ).order_by('-lead_score')
    else:
        businesses = Business.objects.all().order_by('-lead_score')

    if only_no_website:
        businesses = businesses.filter(website__isnull=True) | businesses.filter(website="")

    paginator = Paginator(businesses, 20)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "leads/dashboard.html", {
        "page_obj": page_obj,
        "search_history": search_history,
        "active_query": active_query,
        "only_no_website": only_no_website,
    })



def run_search(request):
    if request.method == "POST":
        query = request.POST.get("query", "").strip()
        if not query:
            return redirect("dashboard")

        scraper = SerpScraper()
        results = scraper.search(query)

        print(f"\n=== SEARCH: '{query}' ===")
        print(f"Results count: {len(results)}")

        saved = 0
        for item in results:
            website = item.get("website")
            lead_score = 10
            if not website:
                lead_score += 50
            if item.get("rating"):
                try:
                    if float(item.get("rating")) >= 4.5:
                        lead_score += 10
                except Exception:
                    pass

            obj, created = Business.objects.get_or_create(
                name=item.get("name"),
                search_query=query,
                defaults={
                    "phone": item.get("phone"),
                    "email": item.get("email"),        # OSM sometimes has this
                    "website": website,
                    "rating": item.get("rating") or 0,
                    "address": item.get("address"),
                    "city": item.get("city") or "Unknown",
                    "country": item.get("country") or "Unknown",
                    "category": item.get("category"),
                    "has_website": bool(website),
                    "lead_score": lead_score,
                }
            )
            if created:
                saved += 1

        print(f"Saved {saved} new businesses")
        return redirect(f"/leads/dashboard/?q={query}")

    return redirect("dashboard")





def export_csv(request):
    query = request.GET.get("q")
    businesses = Business.objects.filter(
        search_query=query
    ).order_by('-lead_score') if query else Business.objects.all()

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="leads_{query or "all"}.csv"'
    writer = csv.writer(response)
    writer.writerow(['Name', 'Phone', 'Email', 'Website', 'Rating', 'Address', 'Category', 'Has Website', 'Lead Score'])
    for biz in businesses:
        writer.writerow([
            biz.name, biz.phone or '', biz.email or '', biz.website or '',
            biz.rating, biz.address or '', biz.category or '',
            'Yes' if biz.website else 'No',
            biz.lead_score,
        ])
    return response


def export_excel(request):
    query = request.GET.get("q")
    businesses = Business.objects.filter(
        search_query=query
    ).order_by('-lead_score') if query else Business.objects.all()

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Leads"
    ws.append(['Name', 'Phone', 'Email', 'Website', 'Rating', 'Address', 'Category', 'Has Website', 'Lead Score'])
    for biz in businesses:
        ws.append([
            biz.name, biz.phone or '', biz.email or '', biz.website or '',
            float(biz.rating) if biz.rating else 0,
            biz.address or '', biz.category or '',
            'Yes' if biz.website else 'No',
            biz.lead_score,
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename="leads_{query or "all"}.xlsx"'
    wb.save(response)
    return response



from .email_finder import find_email

def find_email_for_lead(request, lead_id):
    try:
        biz = Business.objects.get(id=lead_id)
        result = find_email(
            website_url=biz.website,
            business_name=biz.name,
            city=biz.city,
        )
        if result['email']:
            biz.email = result['email']
        if result['facebook_url']:
            biz.facebook_url = result['facebook_url']
        biz.save()
    except Business.DoesNotExist:
        pass

    active_query = request.GET.get("q", "")
    return redirect(f"/leads/dashboard/?q={active_query}")