from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets
from .models import Product, Site
from .serializers import ProductSerializer, SiteSerializer

# --- API (DRF) ---
class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    """
    /api/products/  - lists all products
    /api/products/?site=<site_id_or_name> - filter
    /api/products/{id}/ - detail
    """
    serializer_class = ProductSerializer
    queryset = Product.objects.all()

    def get_queryset(self):
        qs = super().get_queryset()
        site = self.request.query_params.get('site')
        if site:
            # allow name or id
            if site.isdigit():
                qs = qs.filter(site_id=int(site))
            else:
                qs = qs.filter(site__name__iexact=site)
        return qs

class SiteViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SiteSerializer
    queryset = Site.objects.all()

# --- Template Views ---
def site_list_view(request):
    sites = Site.objects.all()
    return render(request, "site_list.html", {"sites": sites})

def site_detail_view(request, site_id):
    site = get_object_or_404(Site, pk=site_id)
    products = site.products.all()
    return render(request, "site_detail.html", {"site": site, "products": products})
