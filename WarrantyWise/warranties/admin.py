from django.contrib import admin
from .models import Product,RepairRequest
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
 list_display=("name","brand","serial_number","user","purchase_date","warranty_expiry"); list_filter=("category","warranty_expiry"); search_fields=("name","brand","serial_number","user__username"); readonly_fields=("warranty_expiry","created_at","updated_at")
@admin.register(RepairRequest)
class RepairAdmin(admin.ModelAdmin):
 list_display=("issue_title","product","user","status","created_at"); list_filter=("status","created_at"); search_fields=("issue_title","product__name","user__username"); list_editable=("status",)
