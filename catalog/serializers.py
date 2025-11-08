from rest_framework import serializers
from .models import Product, Site

class ProductSerializer(serializers.ModelSerializer):
    site = serializers.StringRelatedField()

    class Meta:
        model = Product
        fields = ['id', 'site', 'title', 'price', 'image_url', 'source_product_url', 'scraped_at']

class SiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Site
        fields = ['id', 'name', 'base_url']
