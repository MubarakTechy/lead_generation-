from serpapi import GoogleSearch
from django.conf import settings


class SerpScraper:

    def search(self, query):

        params = {
            "engine": "google_local",
            "q": query,
            "location": "Amsterdam, Netherlands",
            "api_key": settings.SERP_API_KEY
        }

        search = GoogleSearch(params)
        results = search.get_dict()

        businesses = []

        for item in results.get("local_results", []):

            businesses.append({
                "name": item.get("title"),
                "phone": item.get("phone"),
                "website": item.get("website"),
                "rating": item.get("rating"),
                "address": item.get("address"),
            })

        return businesses