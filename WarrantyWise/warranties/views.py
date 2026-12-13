from datetime import date,timedelta
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView,LogoutView
from django.db.models import Q
from django.shortcuts import render,redirect
from django.urls import reverse_lazy
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import RegisterForm,ProductForm,RepairRequestForm
from .models import Product,RepairRequest
def home(request): return redirect("dashboard") if request.user.is_authenticated else render(request,"warranties/home.html")
def register(request):
 if request.user.is_authenticated: return redirect("dashboard")
 form=RegisterForm(request.POST or None)
 if form.is_valid(): user=form.save(); login(request,user); messages.success(request,"Your account is ready."); return redirect("dashboard")
 return render(request,"warranties/register.html",{"form":form})
@login_required
def dashboard(request):
 today=date.today(); p=Product.objects.filter(user=request.user); r=RepairRequest.objects.filter(user=request.user)
 return render(request,"warranties/dashboard.html",{"total_products":p.count(),"active_warranties":p.filter(warranty_expiry__gt=today+timedelta(days=30)).count(),"expiring_warranties":p.filter(warranty_expiry__gte=today,warranty_expiry__lte=today+timedelta(days=30)).count(),"expired_warranties":p.filter(warranty_expiry__lt=today).count(),"total_repairs":r.count(),"pending_repairs":r.filter(status__in=["submitted","in_progress"]).count(),"recent_products":p[:5],"recent_repairs":r[:5]})
class OwnedProducts:
 def get_queryset(self): return Product.objects.filter(user=self.request.user)
class ProductListView(LoginRequiredMixin,ListView):
 model=Product; template_name="warranties/product_list.html"; context_object_name="products"
 def get_queryset(self):
  q=Product.objects.filter(user=self.request.user); today=date.today(); s=self.request.GET.get("status",""); c=self.request.GET.get("category",""); term=self.request.GET.get("q","").strip()
  if s=="active": q=q.filter(warranty_expiry__gt=today+timedelta(days=30))
  elif s=="expiring": q=q.filter(warranty_expiry__gte=today,warranty_expiry__lte=today+timedelta(days=30))
  elif s=="expired": q=q.filter(warranty_expiry__lt=today)
  if c: q=q.filter(category=c)
  if term: q=q.filter(Q(name__icontains=term)|Q(brand__icontains=term)|Q(serial_number__icontains=term))
  return q
 def get_context_data(self,**kw):
  c=super().get_context_data(**kw); c.update(categories=Product.CATEGORIES,selected_status=self.request.GET.get("status",""),selected_category=self.request.GET.get("category",""),search_query=self.request.GET.get("q","")); return c
class WarrantyListView(ProductListView): template_name="warranties/warranty_list.html"
class ProductDetailView(LoginRequiredMixin,OwnedProducts,DetailView): model=Product; template_name="warranties/product_detail.html"; context_object_name="product"
class ProductCreateView(LoginRequiredMixin,CreateView):
 model=Product; form_class=ProductForm; template_name="warranties/product_form.html"; success_url=reverse_lazy("product_list")
 def form_valid(self,f): f.instance.user=self.request.user; messages.success(self.request,"Product registered."); return super().form_valid(f)
class ProductUpdateView(LoginRequiredMixin,OwnedProducts,UpdateView):
 model=Product; form_class=ProductForm; template_name="warranties/product_form.html"; success_url=reverse_lazy("product_list")
 def form_valid(self,f): messages.success(self.request,"Product updated."); return super().form_valid(f)
class ProductDeleteView(LoginRequiredMixin,OwnedProducts,DeleteView):
 model=Product; template_name="warranties/product_confirm_delete.html"; success_url=reverse_lazy("product_list")
 def form_valid(self,f): messages.success(self.request,"Product deleted."); return super().form_valid(f)
class RepairListView(LoginRequiredMixin,ListView):
 model=RepairRequest; template_name="warranties/repair_list.html"; context_object_name="repairs"
 def get_queryset(self):
  q=RepairRequest.objects.filter(user=self.request.user).select_related("product"); s=self.request.GET.get("status",""); return q.filter(status=s) if s in dict(RepairRequest.STATUS) else q
 def get_context_data(self,**kw): c=super().get_context_data(**kw); c.update(statuses=RepairRequest.STATUS,selected_status=self.request.GET.get("status","")); return c
class RepairDetailView(LoginRequiredMixin,DetailView):
 model=RepairRequest; template_name="warranties/repair_detail.html"; context_object_name="repair"
 def get_queryset(self): return RepairRequest.objects.filter(user=self.request.user).select_related("product")
class RepairCreateView(LoginRequiredMixin,CreateView):
 model=RepairRequest; form_class=RepairRequestForm; template_name="warranties/repair_form.html"; success_url=reverse_lazy("repair_list")
 def get_form_kwargs(self): k=super().get_form_kwargs(); k["user"]=self.request.user; return k
 def form_valid(self,f): f.instance.user=self.request.user; messages.success(self.request,"Repair request submitted."); return super().form_valid(f)
