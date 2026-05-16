from django.core.management.base import BaseCommand
from scraper.pipeline import LeadPipeline

class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        query = "plumbers in Amsterdam"

        pipeline = LeadPipeline()

        result = pipeline.run(query, "Amsterdam", "Netherlands")

        self.stdout.write(f"Saved {len(result)} businesses")