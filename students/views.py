from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):

    return HttpResponse(f"the method is {request.method} and the path is {request.path}")