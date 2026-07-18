from django.contrib.auth.models import AbstractUser
from django.db import models

from .managers import UserManager


class User(AbstractUser):
    """
    Custom User Model
    """

    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        TEACHER = "TEACHER", "Teacher"
        STUDENT = "STUDENT", "Student"

    email = models.EmailField(
        unique=True,
        verbose_name="Email Address"
    )

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT
    )

    phone_number = models.CharField(
        max_length=20,
        blank=True
    )

    is_verified = models.BooleanField(
        default=False
    )

    # Timestamp Fields
    is_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    REQUIRED_FIELDS = ["email"]

    class Meta:
        ordering = ["username"]
        verbose_name = "User"
        verbose_name_plural = "Users"

    def __str__(self):
        return self.username


class TeacherProfile(models.Model):
    """
    Teacher Profile Model
    """

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="teacher_profile"
    )

    qualification = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="Qualification"
    )

    experience = models.PositiveIntegerField(
        default=0,
        help_text="Experience in years"
    )

    profile_picture = models.ImageField(
        upload_to="teachers/",
        blank=True,
        null=True
    )

    # Timestamp Fields
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["user__username"]
        verbose_name = "Teacher Profile"
        verbose_name_plural = "Teacher Profiles"

    def __str__(self):
        return f"Teacher: {self.user.username}"


class StudentProfile(models.Model):
    """
    Student Profile Model
    """

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student_profile"
    )

    college = models.CharField(
        max_length=200,
        blank=True
    )

    department = models.CharField(
        max_length=100,
        blank=True
    )

    semester = models.CharField(
        max_length=20,
        blank=True
    )

    roll_number = models.CharField(
        max_length=50,
        unique=True,
        blank=True
    )

    profile_picture = models.ImageField(
        upload_to="students/",
        blank=True,
        null=True
    )

    # Timestamp Fields
    is_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["user__username"]
        verbose_name = "Student Profile"
        verbose_name_plural = "Student Profiles"

    def __str__(self):
        return f"Student: {self.user.username}"