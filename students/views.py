from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from . import forms

# Create your views here.
def register_student(request):

    if request.method == "POST":
        form = forms.StudentForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            
    else:
        form = forms.StudentForm()

    return render(request, "student/register.html", {"form": form,
                "student": data if request.method == "POST" else None})