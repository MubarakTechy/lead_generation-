# leads/models.py
from django.db import models

class Business(models.Model):
    name = models.CharField(max_length=255)

    phone = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    category = models.CharField(max_length=100)

    website = models.URLField(blank=True, null=True)
    has_website = models.BooleanField(default=False)

    rating = models.FloatField(blank=True, null=True)

    source = models.CharField(max_length=50, default="serp+places")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.city}, {self.country}"