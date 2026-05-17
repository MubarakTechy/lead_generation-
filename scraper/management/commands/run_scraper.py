from django.core.management.base import BaseCommand
from scraper.google_maps import SerpScraper
from leads.models import Business


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        scraper = SerpScraper()

        query = "plumbers in Amsterdam"

        results = scraper.search(query)

        count = 0

        for item in results:

            address = item.get("address") or ""

            city = "Amsterdam"
            country = "Netherlands"

            business, created = Business.objects.get_or_create(
                name=item.get("name"),
                defaults={
                    "phone": item.get("phone"),
                    "website": item.get("website"),
                    "rating": item.get("rating") or 0,
                    "address": address,
                    "city": city,
                    "country": country,
                    "category": item.get("category"),
                    "has_website": bool(item.get("website")),
                    "source": "serpapi",
                }
            )

            if created:
                count += 1

        print(f"Saved {count} businesses")