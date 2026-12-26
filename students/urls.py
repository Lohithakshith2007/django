from django.urls import path
from . import views

urlpatterns=[
    path('search/',views.students,name="all_students"),
    path('create/',views.create_student,name="create_student"),
]