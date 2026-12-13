import calendar
from datetime import date
def add_months(day, months):
 if months<0: raise ValueError("Warranty duration cannot be negative")
 idx=day.month-1+months; year=day.year+idx//12; month=idx%12+1
 return date(year,month,min(day.day,calendar.monthrange(year,month)[1]))
def warranty_status(expiry,today=None):
 days=(expiry-(today or date.today())).days
 return "expired" if days<0 else "expiring" if days<=30 else "active"
