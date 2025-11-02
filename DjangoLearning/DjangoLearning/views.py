from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, 'auth/index.html')

def about(request):
    return HttpResponse("This page is created by Rupak Boral")

def contact(request):
    return HttpResponse("I don't want to contact you. Stay away.")