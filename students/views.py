from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.
def students(request):
    name=request.GET.get('name')
    if name is not None:
        return JsonResponse({"received name":name},status=200)
    return JsonResponse({"error":"name parameter is missing"},status=400)

@csrf_exempt
def create_student(request):
    if request.method == 'POST':
        try:
            data=json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"},status=400)

        name = data.get("name")
        age = data.get("age")

        if name is None or age is None:
            return JsonResponse(
                {"error": f"Missing required fields"}, 
                status=400
            )

        return JsonResponse({"message": "Student received","name": name,"age": age}, status=201)
    
    return JsonResponse({"error": "Invalid request method. Use POST."}, status=405)