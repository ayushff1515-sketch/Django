from django.http import HttpResponse
from django.shortcuts import render
def hello(request):
    return render(request,'hello.html')
def welcome(request):
    return render(request,'welcome.html')
def ayush(request):
    return render(request,'ayush.html')