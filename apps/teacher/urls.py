from django.urls import path
from . import views

urlpatterns =[
  path('<str:slug>',views.teacher, name='teacher'),
]