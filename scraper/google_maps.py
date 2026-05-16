import requests
from bs4 import BeautifulSoup

from leads.models import Business


class GoogleMapsScraper:

    def search(self, query):

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        url = f"https://www.google.com/search?q={query}"

        response = requests.get(url, headers=headers)

        soup = BeautifulSoup(response.text, "html.parser")

        results = soup.find_all("h3")

        data = []

        for result in results[:10]:

            try:

                name = result.text

                if name:

                    Business.objects.create(
                        name=name,
                        city="Amsterdam",
                        country="Netherlands",
                        category=query
                    )

                    data.append(name)

                    print(f"Saved: {name}")

            except Exception as e:
                print(e)

        return data