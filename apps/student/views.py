from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from apps.acount.models import Users
# Create your views here.
@login_required
def student(request):
  if request.user.role != Users.Role.STUDENT:
    return redirect('dashboard')
  return render(request, 'student/dashboard.html')