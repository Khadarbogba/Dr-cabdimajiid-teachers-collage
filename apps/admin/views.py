from django.shortcuts import render

# Create your views here.

def admin(request):
  if request.user.role != Users.Role.ADMIN:
    return redirect('dashboard')
  return render(request, 'admin/home.html')