from django.db import models

class Site(models.Model):
    """
    Source site configuration. You can pre-populate these in the admin or via fixtures.
    """
    name = models.CharField(max_length=200, unique=True)
    base_url = models.URLField(help_text="Landing or product list URL for scraping")
    # optional: store CSS selectors to make scraper configurable per-site
    product_selector = models.CharField(max_length=500, blank=True, null=True,
                                        help_text="CSS selector for each product block")
    title_selector = models.CharField(max_length=500, blank=True, null=True)
    price_selector = models.CharField(max_length=500, blank=True, null=True)
    image_selector = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name="products")
    title = models.CharField(max_length=500)
    price = models.CharField(max_length=200)  # store as string for scraped variability
    image_url = models.URLField(max_length=1000, blank=True, null=True)
    scraped_at = models.DateTimeField(auto_now=True)
    source_product_url = models.URLField(max_length=1000, blank=True, null=True)

    class Meta:
        ordering = ['-scraped_at']

    def __str__(self):
        return f"{self.title} ({self.site.name})"
