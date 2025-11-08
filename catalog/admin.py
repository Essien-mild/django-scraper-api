from django.contrib import admin
from .models import Site, Product

@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = ('name', 'base_url')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'site', 'price', 'scraped_at')
    list_filter = ('site',)
    search_fields = ('title', 'price')
