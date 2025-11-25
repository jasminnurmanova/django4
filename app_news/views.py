from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def big(request):
    num1=int(request.GET.get("num1"))
    num2=int(request.GET.get("num2"))
    if num1>num2:
        return HttpResponse(f"{num1}")
    else:
        return HttpResponse(f"{num2}")



