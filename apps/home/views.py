from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404, redirect, render
from apps.admin_p.models import Announcement, Student


def home(request):
  if request.method == "POST":
    student_id = request.POST.get("student_id", "").strip()
    full_name = request.POST.get("full_name", "").strip()
    department = request.POST.get("department", "").strip()
    academic_year = request.POST.get("academic_year", "").strip()

    if student_id and full_name and department and academic_year:
      if not Student.objects.filter(student_id=student_id).exists():
        Student.objects.create(
            student_id=student_id,
            full_name=full_name,
            department=department,
            academic_year=academic_year,
            status="Active",
        )
    return redirect("home")

  students = Student.objects.all()
  announcements = Announcement.objects.all()[:5]
  total_students = 2445 + students.count()

  context = {
      "students": students,
      "announcements": announcements,
      "total_students": total_students,
      "total_teachers": 118,
      "total_departments": 14,
      "pass_rate": "94.2%",
  }
  return render(request, "home.html", context)


def delete_student(request, pk):
  if request.method == "POST":
    student = get_object_or_404(Student, pk=pk)
    student.delete()
  return redirect("home")
