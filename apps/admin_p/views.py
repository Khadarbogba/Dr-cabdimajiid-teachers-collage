from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth.decorators import login_required
from apps.acount.models import Users
from .models import Student, Announcement, NatijoyinkaIyoImtixanadka, Teacher, Department,Admin, Subjects
from .forms import StudentForm, TeacherForm, NatijoyinkaIyoImtixanadkaForm, AnnouncementForm, DepartmentForm
# Create your views here.
@login_required
def admin(request):
  if request.user.role != Users.Role.ADMIN:
    return redirect('dashboard')
  if request.method == "POST":
    form = StudentForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect("student_list")
  else:
    form = StudentForm()
  students = Student.objects.all()
  teachers = Teacher.objects.all()
  depart = Department.objects.all()
  announcements = Announcement.objects.all()[:5]
  total_students = students.count()
  total_teachers = teachers.count()
  total_depart = depart.count()

  context = {
      "students": students,
      "announcements": announcements,
      "total_students": total_students,
      "total_teachers": total_teachers,
      "total_departments": total_depart,
      "pass_rate": "94.2%",
      "form":form,
  }
  return render(request, 'admin/home.html',context)


def users(request):
  user = Users.objects.all()
  context={
    'user' : user,
  }
  return render(request, 'admin/users.html', context)

def student_list(request):
  form = StudentForm()
  students = Student.objects.all()
  announcements = Announcement.objects.all()[:5]
  total_students = 2445 + students.count()
  context = {
      "students": students,
      "announcements": announcements,
      "total_students": total_students,
      'form':form
  }
  return render(request, 'admin/student-list.html', context)

def view_std(request, slug):
  student = get_object_or_404(Student, slug=slug)
  results = student.results.all()

  context = {
      "student": student,
      "results": results,
  }
  return render(request, "admin/view/view_student.html", context)


def teacher_list(request):
  if request.method=="POST":
    form = TeacherForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect("teacher_list")
  else:
    form = TeacherForm()
  teachers = Teacher.objects.all()
  announcements = Announcement.objects.all()[:5]
  total_teachers= 2445 + teachers.count()
  context = {
      "teachers": teachers,
      "announcements": announcements,
      "total_teachers": total_teachers,
      
      
      "form":form,
  }
  return render(request, 'admin/teacher-list.html', context)

def delete_std(request, pk):
  if request.method == "POST":
    student = get_object_or_404(Student, pk=pk)
    student.delete()
  return redirect("admin")

  
def delete_teacher(request, pk):
  if request.method == "POST":
    teacher = get_object_or_404(Teacher, pk=pk)
    teacher.delete()
  return redirect("teacher_list")

def delete_result(request,pk):
  ...
def delete_announcement(request,pk):
  ...
def delete_department(request,pk):
  ...

def department(request):
  departments = Department.objects.all()
  context ={
    'departments' : departments,
  }
  return render(request, 'admin/department.html', context)

def subjects(request):
  subject = Subjects.objects.all()
  context={
    'subject' : subject,
  }
  return render(request, 'admin/subjects.html', context)

def delete_subject(request, pk):
  ...
  
def add_department(request):
  if request.method == 'POST':
    form = DepartmentForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect('department')
  form = DepartmentForm()
  context = {
    'form' : form,
    'link' : 'add_depart'
  }
  return render(request, 'admin/add/add_depart.html', context)

  
def result(request):
  results = NatijoyinkaIyoImtixanadka.objects.all()
  return render(request, 'admin/result.html', {'results' : results})
  
def add_result(request):
  if request.method == 'POST':
    form = NatijoyinkaIyoImtixanadkaForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect('result')
  form = NatijoyinkaIyoImtixanadkaForm()
  context = {
    'form' : form,
    'link' : 'add_result'
  }
  return render(request, 'admin/add/add_result.html', context)

  
def announcements(request):
  announcements = Announcement.objects.all()
  context = {
    'announcements' : announcements,
  }
  return render(request, 'admin/announcement.html', context)
  
def add_announcements(request):
  if request.method == 'POST':
    form = AnnouncementForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect('announcements')
  form = AnnouncementForm()
  context = {
    
    'form' : form,
    'link' : 'add_announcement'
  }
  return render(request, 'admin/add/add_announcement.html', context)

  
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from apps.acount.models import Users
from .models import Student


@login_required
def student_certificate(request, pk=None):
    if request.user.role != Users.Role.ADMIN:
        return redirect("dashboard")

    students = Student.objects.filter(status="Active")
    selected_student = None
    overall_grade = "First Class Honors (A)"

    student_pk = pk or request.GET.get("student")

    if student_pk:
        selected_student = get_object_or_404(Student, pk=student_pk)
        avg_data = selected_student.results.aggregate(avg_score=Avg("marks"))
        average_marks = avg_data["avg_score"]

        if average_marks is not None:
            if average_marks >= 85:
                overall_grade = f"First Class Honors (A) - {average_marks:.1f}%"
            elif average_marks >= 75:
                overall_grade = (
                    f"Second Class Upper (B+) - {average_marks:.1f}%"
                )
            elif average_marks >= 60:
                overall_grade = (
                    f"Second Class Lower (C) - {average_marks:.1f}%"
                )
            elif average_marks >= 50:
                overall_grade = f"Pass (D) - {average_marks:.1f}%"
            else:
                overall_grade = f"Fail (F) - {average_marks:.1f}%"
        else:
            overall_grade = "Pass (Ma jirto natiijo diiwaangashan)"

    context = {
        "students": students,
        "selected_student": selected_student,
        "overall_grade": overall_grade,
        "today": timezone.now().strftime("%Y-%m-%d"),
    }
    return render(request, "admin/certificate.html", context)
