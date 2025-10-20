from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django import forms
from .models import Sale

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = "__all__"
        widgets = {'date': forms.DateInput(attrs={'type':'date'})}

@login_required
def sale_list(request):
    items = Sale.objects.select_related('product','area','reseller','promotion').order_by('-date')
    grand = sum([s.total for s in items])
    return render(request,'sales/sale_list.html',{'items':items,'grand':grand})

@login_required
def sale_create(request):
    form = SaleForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save(); return redirect('sales:sale_list')
    return render(request,'sales/sale_form.html',{'form':form})
