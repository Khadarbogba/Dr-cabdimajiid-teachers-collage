from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Users
from apps.admin_p.models import Student
# Register your models here.
@admin.register(Users)
class CustomUserAdmin(UserAdmin):
  fieldsets = UserAdmin.fieldsets + (
    ('aditional info', {
      'fields' : ('role', 'is_authorized', 'user_id')
    }),
  )
  add_fieldsets = UserAdmin.add_fieldsets + (
    ('aditional info', {
      'fields' : ('email','role', 'is_authorized','user_id')
    }),
  )
