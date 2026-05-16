import requests
from django.conf import settings

class GooglePlaces:

    def enrich(self, name):

        url = "https://maps.googleapis.com/maps/api/place/findplacefromtext/json"

        params = {
            "input": name,
            "inputtype": "textquery",
            "fields": "name,formatted_address,international_phone_number,website,rating",
            "key": settings.GOOGLE_PLACES_API_KEY
        }

        res = requests.get(url, params=params)
        data = res.json()

        candidates = data.get("candidates", [])

        if not candidates:
            return None

        return candidates[0]