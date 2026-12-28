from django.urls import path
from . import views
urlpatterns = [
  path('',views.admin, name='admin'),
  path('users',views.users, name='users'),
  path('delete/<str:pk>/',views.delete_std, name='delete_student'),
  path('teacher/delete/<str:pk>/',views.delete_teacher, name='delete_teacher'),
  path('result/delete/<str:pk>/',views.delete_result, name='delete_result'),
  path('subjecct/delete/<str:pk>/',views.delete_subject, name='delete_subject'),
  path('department/delete/<str:pk>/',views.delete_department, name='delete_department'),
  path('announcements/delete/<str:pk>/',views.delete_announcement, name='delete_announcement'),
  path('student_list',views.student_list, name='student_list'),
  path("students/<str:slug>/", views.view_std, name="view_std"),
    
  path('teacher_list',views.teacher_list, name='teacher_list'),
  path('announcements',views.announcements, name='announcements'),
  path('announcements/add',views.add_announcements, name='add_announcements'),
  path('result',views.result, name='result'),
  path('result/add',views.add_result, name='add_result'),
  path('department',views.department, name='department'),
  path('subjects',views.subjects, name='subjects'),
  path('department/add',views.add_department, name='add_department'),
  path("certificate/", views.student_certificate, name="certificate"),
    path(
        "certificate/<int:pk>/",
        views.student_certificate,
        name="student_certificate",
    ),
]