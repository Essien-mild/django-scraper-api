from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, SiteViewSet, site_list_view, site_detail_view

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'sites', SiteViewSet, basename='site')

urlpatterns = [
    path('api/', include(router.urls)),
    path('', site_list_view, name='site_list'),
    path('site/<int:site_id>/', site_detail_view, name='site_detail'),
]
