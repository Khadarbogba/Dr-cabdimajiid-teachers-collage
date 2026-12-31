from django.db import models
from django.utils.text import slugify
# Create your models here.
GENDER_CHOICES = [
    ("Lab", "Lab"),
    ("Dhidig", "Dhidig"),
]

DEPARTMENT_CHOICES = [
    ("Mathematics", "Mathematics"),
    ("English", "English"),
    ("ECC", "ECC"),
    ("General Science", "General Science"),
    ("Environmental Science", "Environmental Science"),
    ("Moral", "Moral"),
    ("Somali", "Somali"),
    ("ICT & Education", "ICT & Education"),
]

YEAR_CHOICES = [
    ("Sanadka 1-aad", "Sanadka 1-aad"),
    ("Sanadka 2-aad", "Sanadka 2-aad"),
]

PROGRAM_CHOICES = [
    ("Degree", "Degree"),
    ("Diploma", "Diploma"),
]

STATUS_CHOICES = [
    ("Active", "Active"),
    ("Transfered", "Transfered"),
    ("Graduated", "Graduated"),
    ("Dismised", "Dismised"),
]

class HeadOfDepart(models.Model):
    head_id = models.CharField(max_length=50, unique=True)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=50, choices=GENDER_CHOICES)
    qualification = models.CharField(max_length=100, help_text="Tusaale: BSc, MSc, PhD")
    email = models.EmailField(unique=True, blank=True, null=True)
    mobile = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Active")
    hire_date = models.DateField(auto_now_add=True)
    def __str__(self):
        return f"{self.first_name} ({self.head_id})"
      
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    head_of_department = models.ForeignKey(HeadOfDepart, on_delete=models.CASCADE, related_name="departments")
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

      
class Admin(models.Model):
    admin_id = models.CharField(max_length=50, unique=True)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=50, choices=GENDER_CHOICES)
    qualification = models.CharField(max_length=100, help_text="Tusaale: BSc, MSc, PhD")
    email = models.EmailField(unique=True, blank=True, null=True)
    mobile = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Active")
    hire_date = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["first_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.admin_id})"


class Teacher(models.Model):
    teacher_id = models.CharField(max_length=50, unique=True)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=50, choices=GENDER_CHOICES)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="teachers")
    qualification = models.CharField(max_length=100, help_text="Tusaale: BSc, MSc, PhD")
    email = models.EmailField(unique=True, blank=True, null=True)
    mobile = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Active")
    hire_date = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["first_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.teacher_id})"

class Student(models.Model):

  student_id = models.CharField(max_length=50, unique=True)
  first_name = models.CharField(max_length=150)
  midle_name = models.CharField(max_length=150)
  last_name = models.CharField(max_length=150)
  gender = models.CharField(max_length=50, choices=GENDER_CHOICES)
  department = models.ForeignKey(Department, on_delete=models.CASCADE, null=True, related_name="students")
  academic_year = models.CharField(max_length=50, choices=YEAR_CHOICES)
  program = models.CharField(max_length=50, choices=PROGRAM_CHOICES)
  status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Active")
  birth_date = models.DateTimeField()
  mobile = models.IntegerField()
  slug = models.SlugField(max_length=255, unique=True)
  created_at = models.DateTimeField(auto_now_add=True)
  img = models.ImageField(upload_to='profile')

  class Meta:
    ordering = ["-created_at"]

  def __str__(self):
    return f"{self.student_id} - {self.first_name}"
    
  def save(self, *args, **kwargs):
    if not self.slug:
      self.slug = slugify(f"{self.first_name}-{self.last_name}-{self.student_id}")
      super(Student,self).save(*args, **kwargs)

      


class Subjects(models.Model):
  code = models.CharField(max_length=20, unique=True)
  name = models.CharField(max_length=100, unique=True)
  department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="subject")
  macalinka = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name="subjects")
  def __str__(self):
    return f'{self.name} - {self.code}'

class Announcement(models.Model):
  TAG_CHOICES = [
      ("blue", "Imtixaan"),
      ("green", "Diiwaangelin"),
      ("orange", "Shir"),
  ]

  title = models.CharField(max_length=150)
  tag_label = models.CharField(max_length=50, default="Ogeysiis")
  tag_color = models.CharField(max_length=20, choices=TAG_CHOICES, default="blue")
  message = models.TextField()
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ["-created_at"]

  def __str__(self):
    return self.title



class NatijoyinkaIyoImtixanadka(models.Model):
    EXAM_TYPE_CHOICES = [
        ("Midterm", "Midterm (Imtixaanka Dhexe)"),
        ("Final", "Final (Imtixaanka Dhammaadka)"),
        ("Assignment", "Assignment / Quiz"),
    ]

    SEMESTER_CHOICES = [
        ("Semester 1", "Semester 1"),
        ("Semester 2", "Semester 2"),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="results")
    subject = models.ForeignKey(Subjects, on_delete=models.CASCADE, related_name="results")
    academic_year = models.CharField(max_length=50, choices=YEAR_CHOICES)
    semester = models.CharField(max_length=20, choices=SEMESTER_CHOICES)
    exam_type = models.CharField(max_length=30, choices=EXAM_TYPE_CHOICES, default="Final")
    marks = models.DecimalField(max_digits=5, decimal_places=2, help_text="Dhibcaha (tusaale: 85.50)")
    grade = models.CharField(max_length=5, blank=True)
    remarks = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Natiijada Imtixaanka"
        verbose_name_plural = "Natiijooyinka iyo Imtixaanadka"

    def save(self, *args, **kwargs):
        # Si otomaatig ah u xisaabi darajada (Grade) iyadoo lagu saleynayo dhibcaha
        if self.marks >= 90:
            self.grade = "A+"
        elif self.marks >= 85:
            self.grade = "A"
        elif self.marks >= 80:
            self.grade = "A-"
        elif self.marks >= 75:
            self.grade = "B+"
        elif self.marks >= 70:
            self.grade = "B"
        elif self.marks >= 60:
            self.grade = "C"
        elif self.marks >= 50:
            self.grade = "D"
        else:
            self.grade = "F"
        super(NatijoyinkaIyoImtixanadka, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.first_name} - {self.subject}: {self.marks} ({self.grade})"

