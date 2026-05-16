from serpapi import GoogleSearch
from django.conf import settings

class SerpScraper:

    def search(self, query):

        params = {
            "engine": "google",
            "q": query,
            "api_key": settings.SERP_API_KEY,
        }

        search = GoogleSearch(params)
        results = search.get_dict()

        leads = []

        for r in results.get("organic_results", []):

            title = r.get("title", "")
            link = r.get("link", "")

    
            if not title or not link:
                continue

            bad_keywords = [
                "pdf", "wiki", "wikipedia",
                "government", ".gov",
                "document", "file"
            ]

            if any(bad in link.lower() for bad in bad_keywords):
                continue

            if len(title) < 3:
                continue

   
            leads.append({
                "name": title,
                "website": link,
                "source": "serpapi"
            })

        print(f"✅ Clean leads found: {len(leads)}")

        return leads