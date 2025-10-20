from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django import forms
from .models import Promotion, PromoEvent

is_admin = user_passes_test(lambda u: u.is_authenticated and u.groups.filter(name='Admin').exists())

class PromotionForm(forms.ModelForm):
    class Meta: model = Promotion; fields = "__all__"

class EventForm(forms.ModelForm):
    class Meta:
        model = PromoEvent; fields = "__all__"
        widgets = {'date': forms.DateInput(attrs={'type':'date'})}

@login_required
def promotion_list(request):
    return render(request,'promotion/promotion_list.html',{'items':Promotion.objects.all()})

@login_required 
@is_admin
def promotion_create(request):
    form = PromotionForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save(); return redirect('promotion:promotion_list')
    return render(request,'promotion/promotion_form.html',{'form':form})

@login_required 
@is_admin
def promotion_delete(request, pk):
    get_object_or_404(Promotion, pk=pk).delete()
    return redirect('promotion:promotion_list')

@login_required
def event_list(request):
    return render(request,'promotion/event_list.html',{'items':PromoEvent.objects.select_related('promotion')})

@login_required 
@is_admin
def event_create(request):
    form = EventForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save(); return redirect('promotion:event_list')
    return render(request,'promotion/event_form.html',{'form':form})
