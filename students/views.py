from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.
def dashboard(request):
    return render(request,'student/dashboard.html',{
    "students": [
        {"name": "John", "age": 20},
        {"name": "Alex", "age": 17},
        {"name": "Sam", "age": 22}
    ]
})