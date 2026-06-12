from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'vanilla/index2.html')

def order(request):
    return render(request, 'vanilla/order.html')

