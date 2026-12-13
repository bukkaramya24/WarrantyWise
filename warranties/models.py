from datetime import date
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from .utils import add_months,warranty_status
class Product(models.Model):
 CATEGORIES=[("electronics","Electronics"),("appliances","Home Appliances"),("mobile","Mobile & Accessories"),("computer","Computers"),("furniture","Furniture"),("other","Other")]
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="products")
 name=models.CharField(max_length=120); brand=models.CharField(max_length=100); category=models.CharField(max_length=20,choices=CATEGORIES)
 serial_number=models.CharField(max_length=100); purchase_date=models.DateField(); purchase_price=models.DecimalField(max_digits=12,decimal_places=2); warranty_months=models.PositiveSmallIntegerField(); warranty_expiry=models.DateField(editable=False); description=models.TextField(blank=True)
 created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
 class Meta:
  ordering=["-created_at"]; constraints=[models.UniqueConstraint(fields=["user","serial_number"],name="unique_serial_per_user")]
 def clean(self):
  e={}
  if self.purchase_date and self.purchase_date>date.today(): e["purchase_date"]="Purchase date cannot be in the future."
  if self.warranty_months is not None and not 1<=self.warranty_months<=120: e["warranty_months"]="Enter a duration from 1 to 120 months."
  if self.purchase_price is not None and self.purchase_price<0: e["purchase_price"]="Price cannot be negative."
  if e: raise ValidationError(e)
 def save(self,*a,**kw):
  if self.purchase_date and self.warranty_months is not None: self.warranty_expiry=add_months(self.purchase_date,self.warranty_months)
  self.full_clean(); super().save(*a,**kw)
 @property
 def status(self): return warranty_status(self.warranty_expiry)
 @property
 def remaining_days(self): return (self.warranty_expiry-date.today()).days
 def __str__(self): return f"{self.name} ({self.serial_number})"
class RepairRequest(models.Model):
 STATUS=[("submitted","Submitted"),("in_progress","In Progress"),("resolved","Resolved"),("rejected","Rejected")]
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="repair_requests"); product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name="repair_requests")
 issue_title=models.CharField(max_length=150); description=models.TextField(); status=models.CharField(max_length=20,choices=STATUS,default="submitted"); admin_notes=models.TextField(blank=True); created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
 class Meta: ordering=["-created_at"]
 def clean(self):
  if self.product_id and self.user_id and self.product.user_id!=self.user_id: raise ValidationError({"product":"You can only request repairs for your own products."})
 def save(self,*a,**kw): self.full_clean(); super().save(*a,**kw)
 def __str__(self): return f"{self.issue_title} – {self.product.name}"
