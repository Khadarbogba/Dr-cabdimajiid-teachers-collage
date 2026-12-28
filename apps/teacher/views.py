from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from apps.acount.models import Users
# Create your views here.
@login_required
def teacher(request, slug):
  if request.user.role != Users.Role.TEACHER:
    return redirect('dashboard')
  return render(request, 'teacher/dashboard.html')