from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse

# Create your views here.
def students(request):
    return HttpResponse(f"all students")

def students_id(request, student_id):
    url=reverse("student_id", kwargs={"student_id": student_id})
    return HttpResponse(f"Student ID: {student_id} and the URL is {url}")

def profile(request, name):
    return HttpResponse(f"Welcome {name}")