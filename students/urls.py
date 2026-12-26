from django.urls import path
from . import views

urlpatterns=[
    path('',views.students,name="all_students"),
    path('<int:student_id>/',views.students_id,name="student_id"),
    path('profile/<str:name>/',views.profile,name="profile")
]