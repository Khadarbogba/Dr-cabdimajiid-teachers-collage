from django.contrib import admin
from .models import Student, Announcement, NatijoyinkaIyoImtixanadka, Teacher, Department,Subjects, Admin, HeadOfDepart
# Register your models here.
admin.site.register(Student)
admin.site.register(Department)
admin.site.register(NatijoyinkaIyoImtixanadka)
admin.site.register(Teacher)
admin.site.register(Announcement)
admin.site.register(Subjects)
admin.site.register(Admin)
admin.site.register(HeadOfDepart)