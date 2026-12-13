# WarrantyWise – Product Warranty & Repair Tracking System
A Django application for personal product registration, warranty tracking and repair request management. Each customer can access only their own records.

## Features
- Registration, login and logout with Django authentication.
- Dashboard statistics for products, active/expiring/expired warranties and repair requests.
- Product create, list, detail, update and delete using Django ModelForms and class-based views.
- Calendar-month warranty expiry calculation, including month ends and leap years.
- Warranty status and category filters, search and remaining-day display.
- Repair submission, history and status tracking. Staff manage statuses through Django Admin.
- DRF product and repair APIs with authenticated, user-scoped querysets.

## Stack
Python, Django 5.2, Django REST Framework, SQLite, Django Templates, Bootstrap 5, HTML, CSS and JavaScript.

## Structure
`config/` project settings and URLs; `warranties/` models, forms, views, APIs, tests, templates and static assets; `templates/` shared base; `static/` project assets; `media/` uploads directory.

## Windows PowerShell installation
Extract the ZIP and open the `WarrantyWise` folder in VS Code. In its terminal run:
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py check
python manage.py makemigrations warranties
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again. Visit http://127.0.0.1:8000/. Admin: http://127.0.0.1:8000/admin/.

## API
Login is required. Session authentication is supported. `GET/POST /api/products/` lists/creates the signed-in user's products. `GET/PUT/PATCH/DELETE /api/products/<id>/` accesses one owned product. `GET/POST /api/repairs/` lists/creates repair requests. `GET/PUT/PATCH/DELETE /api/repairs/<id>/` accesses one owned repair request. Only staff can update repair status/administrative notes.

## Tests
Run `python manage.py test`. The tests cover month-end/leap-year calculation, saved expiry, login protection, user-scoped product detail, repair ownership and API scoping.

SQLite database and virtual environment are intentionally not included in the ZIP.
