from django import forms
from .models import Department, Student, Teacher, Announcement, NatijoyinkaIyoImtixanadka


# =========================
# DEPARTMENT FORM (WAAXDA)
# =========================

class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department

        fields = [
            'name',
            'code',
            'head_of_department',
            'description',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Magaca waaxda (tusaale: Mathematics)'
            }),

            'code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Koodhka waaxda (tusaale: MATH)'
            }),

            'head_of_department': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Madaxa waaxda (ikhtiyaari)'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Sharaxaad gaaban oo ku saabsan waaxda...'
            }),
        }


# =========================
# STUDENT FORM
# =========================

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'student_id',
            'first_name',
            'midle_name',
            'last_name',
            'gender',
            'department',
            'academic_year',
            'program',
            'status',
            'birth_date',
            'mobile',
        ]

        widgets = {
            'student_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'DACTE/2026/105'
            }),

            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'First Name'
            }),

            'midle_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Middle Name'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Last Name'
            }),

            'gender': forms.Select(attrs={
                'class': 'form-control'
            }),

            'department': forms.Select(attrs={
                'class': 'form-control'
            }),

            'academic_year': forms.Select(attrs={
                'class': 'form-control'
            }),

            'program': forms.Select(attrs={
                'class': 'form-control'
            }),

            'status': forms.Select(attrs={
                'class': 'form-control'
            }),

            'birth_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'mobile': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone Number'
            }),
        }


# =========================
# TEACHER FORM
# =========================

class TeacherForm(forms.ModelForm):

    class Meta:
        model = Teacher

        fields = [
            'teacher_id',
            'first_name',
            'last_name',
            'gender',
            'department',
            'qualification',
            'email',
            'mobile',
            'status',
        ]

        widgets = {
            'teacher_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'DACTE/TCH/001'
            }),

            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'First Name'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Last Name'
            }),

            'gender': forms.Select(attrs={
                'class': 'form-control'
            }),

            'department': forms.Select(attrs={
                'class': 'form-control'
            }),

            'qualification': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'BSc, MSc, PhD'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'teacher@example.com'
            }),

            'mobile': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+2519XXXXXXXX'
            }),

            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
        }


# =========================
# ANNOUNCEMENT FORM (OGAYSIISYADA)
# =========================

class AnnouncementForm(forms.ModelForm):

    class Meta:
        model = Announcement

        fields = [
            'title',
            'tag_label',
            'tag_color',
            'message',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Cinwaanka ogaysiiska'
            }),

            'tag_label': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tusaale: Ogeysiis'
            }),

            'tag_color': forms.Select(attrs={
                'class': 'form-control'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Qor fariinta ogaysiiska halkan...'
            }),
        }


# =========================
# RESULTS / EXAM FORM (NATIIJOOYINKA)
# =========================

class NatijoyinkaIyoImtixanadkaForm(forms.ModelForm):

    class Meta:
        model = NatijoyinkaIyoImtixanadka

        fields = [
            'student',
            'subject',
            'academic_year',
            'semester',
            'exam_type',
            'marks',
            'remarks',
        ]

        widgets = {
            'student': forms.Select(attrs={
                'class': 'form-control'
            }),

            'subject': forms.Select(attrs={
                'class': 'form-control',
                
            }),

            'academic_year': forms.Select(attrs={
                'class': 'form-control'
            }),

            'semester': forms.Select(attrs={
                'class': 'form-control'
            }),

            'exam_type': forms.Select(attrs={
                'class': 'form-control'
            }),

            'marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0',
                'max': '100',
                'placeholder': 'Tusaale: 85.50'
            }),

            'remarks': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Faallo gaaban (ikhtiyaari)'
            }),
        }

    def clean_marks(self):
        marks = self.cleaned_data.get('marks')
        if marks is not None and (marks < 0 or marks > 100):
            raise forms.ValidationError("Dhibcuhu waa inay u dhexeeyaan 0 iyo 100.")
        return marks
