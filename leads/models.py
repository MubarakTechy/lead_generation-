from django.db import models

class Business(models.Model):
    name        = models.CharField(max_length=255)
    phone       = models.CharField(max_length=50, blank=True, null=True)
    email       = models.EmailField(blank=True, null=True)
    website     = models.URLField(blank=True, null=True)
    rating      = models.FloatField(default=0)
    address     = models.TextField(blank=True, null=True)
    city        = models.CharField(max_length=100, blank=True, null=True)
    country     = models.CharField(max_length=100, blank=True, null=True)
    category    = models.CharField(max_length=100, blank=True, null=True)
    has_website = models.BooleanField(default=False)
    lead_score  = models.IntegerField(default=0)
    search_query = models.CharField(max_length=255, blank=True, null=True)  # NEW
    facebook_url = models.URLField(blank=True, null=True)


    def __str__(self):
        return f"{self.name} - {self.city} - {self.category}"