import sys
import django
import os

sys.path.append('.')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'leadfinder.settings')
django.setup()

from scraper.google_maps import SerpScraper

scraper = SerpScraper()
results = scraper.search("barbers in London")

print(f"\nTotal: {len(results)}")
for r in results[:5]:
    print(r)