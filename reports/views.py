from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.db.models import Sum, F, DecimalField
from sales.models import Sale
from promotion.models import Promotion
from django.contrib.auth.decorators import login_required
from catalog.models import Product

from collections import defaultdict

@login_required
def dashboard(request):
    if request.user.groups.filter(name='Admin').exists():
        return render(request, 'reports/admin_dashboard.html')
    else:
        products = Product.objects.filter(is_active=True)
        return render(request, 'reports/user_dashboard.html', {
            'products': products
        })
    
def landing_page(request):
    products = Product.objects.filter(is_active=True)
    return render(request, 'reports/landing.html', {'products': products})


def api_sales_by_day(request):
    data = defaultdict(float)

    # Loop manual semua sale
    for sale in Sale.objects.all():
        try:
            d = sale.date.strftime('%d-%m')  # Format tanggal
        except:
            d = str(sale.date)
        data[d] += float(sale.qty * sale.unit_price)

    # Convert ke list JSON
    labels = list(data.keys())
    values = list(data.values())

    return JsonResponse({"labels": labels, "data": values})

def api_area_share(request):
    qs = Sale.objects.values('area__name').annotate(t=Sum(F('qty')*F('unit_price'), output_field=DecimalField())).order_by('-t')
    return JsonResponse({"labels":[x['area__name'] or 'N/A' for x in qs],
                         "data":[float(x['t'] or 0) for x in qs]})

def api_promo_roi(request):
    labels, data = [], []
    for p in Promotion.objects.all():
        rev = Sale.objects.filter(promotion=p).aggregate(v=Sum(F('qty')*F('unit_price'), output_field=DecimalField()))['v'] or 0
        labels.append(p.name); data.append( float(rev) / float(p.budget or 1) )
    return JsonResponse({"labels":labels,"data":data})
