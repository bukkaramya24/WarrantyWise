from datetime import date
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from .models import Product,RepairRequest
from .utils import add_months
class WarrantyWiseTests(TestCase):
 def setUp(self):
  self.u=User.objects.create_user(username="alice",password="StrongPass123!"); self.other=User.objects.create_user(username="bob",password="StrongPass123!")
  self.p=Product.objects.create(user=self.u,name="Phone",brand="Acme",category="mobile",serial_number="A1",purchase_date=date(2024,1,31),purchase_price="500",warranty_months=1)
 def test_month_end_leap_year(self): self.assertEqual(add_months(date(2024,1,31),1),date(2024,2,29))
 def test_expiry_saved(self): self.assertEqual(self.p.warranty_expiry,date(2024,2,29))
 def test_other_user_cannot_view_product(self):
  self.client.login(username="bob",password="StrongPass123!"); self.assertEqual(self.client.get(reverse("product_detail",args=[self.p.pk])).status_code,404)
 def test_login_required(self): self.assertEqual(self.client.get(reverse("product_list")).status_code,302)
 def test_repair_owner_validation(self):
  with self.assertRaises(Exception): RepairRequest.objects.create(user=self.other,product=self.p,issue_title="Issue",description="Details")
 def test_api_is_user_scoped(self):
  c=APIClient(); c.login(username="alice",password="StrongPass123!"); self.assertEqual(len(c.get("/api/products/").data),1); c.logout(); c.login(username="bob",password="StrongPass123!"); self.assertEqual(len(c.get("/api/products/").data),0)
