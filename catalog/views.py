from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django import forms
from .models import Product, PriceDiscount

is_admin = user_passes_test(lambda u: u.is_authenticated and u.groups.filter(name='Admin').exists())

class ProductForm(forms.ModelForm):
    class Meta: model = Product; fields = "__all__"

class PriceForm(forms.ModelForm):
    class Meta: model = PriceDiscount; fields = "__all__"

@login_required
def product_list(request):
    items = Product.objects.all()  # ✅ Ambil semua data
    return render(request, 'catalog/product_list.html', {'items': items})

@login_required
@is_admin
def product_create(request):
    form = ProductForm(request.POST or None, request.FILES or None)  # ✅ TAMBAH request.FILES
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('catalog:product_list')
        else:
            print(form.errors)
    return render(request, 'catalog/product_form.html', {'form': form, 'mode': 'Tambah'})

@login_required
@is_admin
def product_edit(request, pk):
    obj = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, request.FILES or None, instance=obj)  # ✅ TAMBAH request.FILES
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('catalog:product_list')
    return render(request, 'catalog/product_form.html', {'form': form, 'mode': 'Edit'})

@login_required 
@is_admin
def product_delete(request, pk):
    get_object_or_404(Product, pk=pk).delete()
    return redirect('catalog:product_list')

@login_required
def price_list(request):
    return render(request, 'catalog/price_list.html', {'items': PriceDiscount.objects.select_related('product')})

@login_required 
@is_admin
def price_create(request):
    form = PriceForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save(); return redirect('catalog:price_list')
    return render(request, 'catalog/price_form.html', {'form': form})

@login_required 
@is_admin
def price_delete(request, pk):
    get_object_or_404(PriceDiscount, pk=pk).delete()
    return redirect('catalog:price_list')
