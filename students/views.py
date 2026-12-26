from django.shortcuts import render
from django.http import HttpResponse,JsonResponse

# Create your views here.
def students(request):
    students={"students": ["Alice", "Bob", "Charlie"]}
    return JsonResponse(students,status=200)

def students_id(request, student_id):
    if student_id >=100 :
        return JsonResponse({"message": "Student not found"},status=404)
    return JsonResponse({"student_id": student_id, "name": "Lohith"},status=200)

def create_student(request):
    return JsonResponse({"message": "Student created successfully"},status=201)

