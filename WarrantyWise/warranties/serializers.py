from rest_framework import serializers
from .models import Product,RepairRequest
class ProductSerializer(serializers.ModelSerializer):
 warranty_status=serializers.CharField(source="status",read_only=True); remaining_days=serializers.IntegerField(read_only=True)
 class Meta:
  model=Product; fields=["id","name","brand","category","serial_number","purchase_date","purchase_price","warranty_months","warranty_expiry","warranty_status","remaining_days","description"]; read_only_fields=["id","warranty_expiry","warranty_status","remaining_days"]
class RepairRequestSerializer(serializers.ModelSerializer):
 product_name=serializers.CharField(source="product.name",read_only=True)
 class Meta:
  model=RepairRequest; fields=["id","product","product_name","issue_title","description","status","admin_notes","created_at","updated_at"]; read_only_fields=["id","status","admin_notes","created_at","updated_at"]
 def validate_product(self,v):
  if v.user_id!=self.context["request"].user.id: raise serializers.ValidationError("Select one of your own products.")
  return v
