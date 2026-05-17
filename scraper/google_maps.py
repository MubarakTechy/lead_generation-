from serpapi import GoogleSearch
from django.conf import settings


class SerpScraper:

    def search(self, query):

        print(f"\n=== SEARCH: {query} ===")

        # FIX QUERY FORMAT
        query = query.replace(" in ", " ")

        params = {
            "engine": "google_maps_search",
            "q": query,
            "hl": "en",
            "api_key": settings.SERPAPI_KEY,

            # 🔥 IMPORTANT: helps return real map results
            "type": "search"
        }

        search = GoogleSearch(params)
        data = search.get_dict()

        print("FULL RESPONSE:", data.keys())

        if "error" in data:
            print("SERPAPI ERROR:", data["error"])
            return []

        results = data.get("local_results") or []

        print("RESULTS FOUND:", len(results))

        businesses = []

        for item in results:

            businesses.append({
                "name": item.get("title"),
                "phone": item.get("phone"),
                "website": item.get("website"),
                "rating": item.get("rating"),
                "address": item.get("address"),
                "category": item.get("type"),
                "has_website": bool(item.get("website")),
            })

        return businesses[:100]