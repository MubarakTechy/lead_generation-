from scraper.serp import SerpScraper
from scraper.google_places import GooglePlaces
from leads.models import Business

class LeadPipeline:

    def run(self, query, city="Unknown", country="Unknown"):

        serp = SerpScraper()
        places = GooglePlaces()

        results = serp.search(query)

        saved = []

        for r in results:

            enriched = places.enrich(r["name"])

            business = Business.objects.create(
                name=r["name"],
                website=r.get("website"),
                city=city,
                country=country,
                category=query,

                phone=enriched.get("international_phone_number") if enriched else None,
                rating=enriched.get("rating") if enriched else None,
            )

            saved.append(business.name)

        return saved