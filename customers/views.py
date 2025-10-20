from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Customer, Feedback
from django import forms

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['rating', 'complaint', 'suggestion']

@login_required
def feedback_create(request):
    customer = Customer.objects.get(user=request.user)   # 🔍 user otomatis jadi customer
    form = FeedbackForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        fb = form.save(commit=False)
        fb.customer = customer
        fb.save()
        return redirect('reports:dashboard')  # Setelah kirim, kembali ke dashboard user
    return render(request,'customers/feedback_form.html',{'form':form})

# ADMIN LIHAT FEEDBACK
from django.contrib.auth.decorators import user_passes_test

def is_admin(user):
    return user.groups.filter(name='Admin').exists()

@login_required
@user_passes_test(is_admin)
def feedback_list(request):
    items = Feedback.objects.select_related('customer')
    return render(request,'customers/feedback_list.html',{'items':items})

@login_required
@user_passes_test(is_admin)
def customer_list(request):
    customers = Customer.objects.select_related('user')
    return render(request, 'customers/customer_list.html', {'customers': customers})
