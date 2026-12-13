from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Product,RepairRequest
class RegisterForm(UserCreationForm):
 email=forms.EmailField(required=True); first_name=forms.CharField(required=True)
 class Meta: model=User; fields=("first_name","last_name","username","email","password1","password2")
class ProductForm(forms.ModelForm):
 class Meta:
  model=Product; fields=["name","brand","category","serial_number","purchase_date","purchase_price","warranty_months","description"]; widgets={"purchase_date":forms.DateInput(attrs={"type":"date"}),"description":forms.Textarea(attrs={"rows":4})}
 def __init__(self,*a,**kw):
  super().__init__(*a,**kw)
  for f in self.fields.values(): f.widget.attrs["class"]="form-control"
  self.fields["category"].widget.attrs["class"]="form-select"; self.fields["warranty_months"].widget.attrs.update({"min":1,"max":120}); self.fields["purchase_price"].widget.attrs.update({"min":0,"step":"0.01"})
 def clean_serial_number(self):
  v=self.cleaned_data["serial_number"].strip(); qs=Product.objects.filter(user=self.instance.user,serial_number__iexact=v) if self.instance.pk else Product.objects.none()
  if qs.exclude(pk=self.instance.pk).exists(): raise forms.ValidationError("This serial number is already registered.")
  return v
class RepairRequestForm(forms.ModelForm):
 class Meta: model=RepairRequest; fields=["product","issue_title","description"]; widgets={"description":forms.Textarea(attrs={"rows":5})}
 def __init__(self,*a,user=None,**kw):
  super().__init__(*a,**kw); self.fields["product"].queryset=Product.objects.filter(user=user) if user else Product.objects.none()
  for f in self.fields.values(): f.widget.attrs["class"]="form-control"
  self.fields["product"].widget.attrs["class"]="form-select"
