from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
def students(request):
    name=request.GET.get('name')
    if name is not None:
        return JsonResponse({"received name":name},status=200)
    return JsonResponse({"error":"name parameter is missing"},status=400)

@csrf_exempt
def create_student(request):
    if request.method == 'POST':
        name = request.GET.get('name')
        age = request.GET.get('age')
        return JsonResponse({"message": f"Student {name} of age {age} created successfully."}, status=201)
    return JsonResponse({"error": "Invalid request method. Use POST."}, status=405)