from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Product,RepairRequest
from .serializers import ProductSerializer,RepairRequestSerializer
class ProductViewSet(viewsets.ModelViewSet):
 serializer_class=ProductSerializer; permission_classes=[IsAuthenticated]
 def get_queryset(self): return Product.objects.filter(user=self.request.user)
 def perform_create(self,s): s.save(user=self.request.user)
class RepairRequestViewSet(viewsets.ModelViewSet):
 serializer_class=RepairRequestSerializer; permission_classes=[IsAuthenticated]
 def get_queryset(self): return RepairRequest.objects.filter(user=self.request.user).select_related("product")
 def perform_create(self,s): s.save(user=self.request.user)
 def perform_update(self,s):
  obj=self.get_object()
  if self.request.user.is_staff: s.save()
  else: s.save(status=obj.status,admin_notes=obj.admin_notes)
