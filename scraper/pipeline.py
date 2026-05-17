from scraper.serp import SerpScraper
from leads.models import Business

class LeadPipeline:

    def run(self, query, city="Unknown", country="Unknown"):

        scraper = SerpScraper()
        leads = scraper.search(query)

        saved = 0

        for lead in leads:

            # prevent duplicates
            if Business.objects.filter(
                name=lead["name"],
                website=lead.get("website")
            ).exists():
                continue

            Business.objects.create(
                name=lead["name"],
                website=lead.get("website"),
                city=city,
                country=country,
                category=query,
                has_website=bool(lead.get("website")),
                source="serpapi"
            )

            saved += 1

        return saved