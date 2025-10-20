from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django import forms
from .models import Area, Reseller

is_admin = user_passes_test(lambda u: u.is_authenticated and u.groups.filter(name='Admin').exists())

class AreaForm(forms.ModelForm):
    class Meta: model = Area; fields = "__all__"

class ResellerForm(forms.ModelForm):
    class Meta: model = Reseller; fields = "__all__"

@login_required
def area_list(request):
    return render(request,'distribution/area_list.html',{'items':Area.objects.all()})

@login_required 
@is_admin
def area_create(request):
    form = AreaForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save(); return redirect('distribution:area_list')
    return render(request,'distribution/area_form.html',{'form':form})

@login_required 
@is_admin
def area_delete(request, pk):
    get_object_or_404(Area, pk=pk).delete()
    return redirect('distribution:area_list')

@login_required
def reseller_list(request):
    return render(request,'distribution/reseller_list.html',{'items':Reseller.objects.select_related('area')})

@login_required 
@is_admin
def reseller_create(request):
    form = ResellerForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save(); return redirect('distribution:reseller_list')
    return render(request,'distribution/reseller_form.html',{'form':form})

@login_required 
@is_admin
def reseller_delete(request, pk):
    get_object_or_404(Reseller, pk=pk).delete()
    return redirect('distribution:reseller_list')
