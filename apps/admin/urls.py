from django.urls import path
from . import views

urlpatterns =[
  path('admina',views.admin, name='admin'),
]