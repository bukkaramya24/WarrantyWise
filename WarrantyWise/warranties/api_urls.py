from rest_framework.routers import DefaultRouter
from .api_views import ProductViewSet,RepairRequestViewSet
r=DefaultRouter(); r.register("products",ProductViewSet,basename="api-products"); r.register("repairs",RepairRequestViewSet,basename="api-repairs")
urlpatterns=r.urls
