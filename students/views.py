from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.
def dashboard(request):
    return render(request,'student/dashboard.html',{"name":"lohith","age":19,"course":"CSE"})