from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Users
from apps.admin_p.models import Student, Admin, Teacher


def _user_id_exists(user_id):
  if not user_id:
    return False
  return (
      Student.objects.filter(student_id=user_id).exists()
      or Admin.objects.filter(admin_id=user_id).exists()
      or Teacher.objects.filter(teacher_id=user_id).exists()
  )


def signup(request):
  if request.user.is_authenticated:
    return redirect("dashboard")

  if request.method == "POST":
    user_id = request.POST.get("userid").strip()
    username = (request.POST.get("username") or "").strip()
    email = (request.POST.get("email") or "").strip()
    password = request.POST.get("password") or ""
    confirm_password = request.POST.get("confirm_password") or ""

    if password != confirm_password:
      messages.error(request, "Passwords do not match.")
      return redirect("signup")

    if not _user_id_exists(user_id):
      messages.error(request, "User ID does not exist.")
      return redirect("signup")

    if Users.objects.filter(user_id=user_id).exists():
      messages.error(request, "An account with this User ID already exists.")
      return redirect("signup")

    if Users.objects.filter(username=username).exists():
      messages.error(request, "Username already exists.")
      return redirect("signup")

    if Users.objects.filter(email__iexact=email).exists():
      messages.error(request, "Email already exists.")
      return redirect("signup")

    Users.objects.create_user(
        username=username,
        email=email,
        password=password,
        user_id=user_id,
    )
    messages.success(request, "Account created successfully. Please log in.")
    return redirect("login")

  return render(request, "signup.html")


def login_view(request):
  if request.user.is_authenticated:
    return redirect("dashboard")

  if request.method == "POST":
    user_id = (request.POST.get("userid") or "").strip()
    username = (request.POST.get("username") or "").strip()
    password = request.POST.get("password") or ""

    if not _user_id_exists(user_id):
      messages.error(request, "ID-ga lama helin.")
      return redirect("login")

    user = authenticate(request, username=username, password=password)

    # Hubi in user_id-ga la geliyay uu la mid yahay kan ku jira akoonka
    if user is not None and getattr(user, "user_id", None) == user_id:
      login(request, user)
      return redirect("dashboard")

    messages.error(request, "Xogta aad galisay waa khalad.")

  return render(request, "login.html")


def logout_view(request):
  logout(request)
  return redirect("home")


@login_required
def dashboard(request):
  role = getattr(request.user, "role", None)

  if role == Users.Role.STUDENT:
    return redirect("student")
  if role == Users.Role.TEACHER:
    return redirect("teacher")
  if role == Users.Role.ADMIN:
    return redirect("admin")
  

  return redirect("home")
