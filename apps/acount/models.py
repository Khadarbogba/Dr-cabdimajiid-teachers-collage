from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
# Create your models here.
class Users(AbstractUser):
  class Role(models.TextChoices):
    ADMIN = "ADMIN", _("admin")
    HEAD = "HEAD", _("head")
    TEACHER = "TEACHER", _("teacher")
    STUDENT = "STUDENT", _("student")
  user_id = models.CharField(max_length=20, unique=True)
  email = models.EmailField(unique=True)
  role = models.CharField(max_length=10, choices=Role.choices, default=Role.STUDENT)
  is_authorized = models.BooleanField(default=True)
