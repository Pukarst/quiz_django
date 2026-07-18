from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, TeacherProfile, StudentProfile


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """
    Admin configuration for Custom User Model.
    """

    list_display = (
        "username",
        "email",
        "role",
        "is_verified",
        "is_staff",
        "is_active",
        "date_joined",
    )

    list_filter = (
        "role",
        "is_verified",
        "is_staff",
        "is_superuser",
        "is_active",
    )

    search_fields = (
        "username",
        "email",
        "first_name",
        "last_name",
        "phone_number",
    )

    ordering = ("username",)

    readonly_fields = (
        "date_joined",
        "last_login",
        "created_at",
        "updated_at",
    )

    fieldsets = (
        ("Login Information", {
            "fields": (
                "username",
                "password",
            )
        }),

        ("Personal Information", {
            "fields": (
                "first_name",
                "last_name",
                "email",
                "phone_number",
            )
        }),

        ("Role", {
            "fields": (
                "role",
                "is_verified",
            )
        }),

        ("Permissions", {
            "fields": (
                "is_active",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            )
        }),

        ("Important Dates", {
            "fields": (
                "last_login",
                "date_joined",
                "created_at",
                "updated_at",
            )
        }),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "email",
                    "password1",
                    "password2",
                    "role",
                    "is_verified",
                    "is_staff",
                    "is_superuser",
                ),
            },
        ),
    )


@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    """
    Admin configuration for Teacher Profile.
    """

    list_display = (
        "user",
        "qualification",
        "experience",
        "created_at",
    )

    search_fields = (
        "user__username",
        "user__email",
        "qualification",
    )

    list_filter = (
        "experience",
    )

    ordering = (
        "user__username",
    )


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    """
    Admin configuration for Student Profile.
    """

    list_display = (
        "user",
        "college",
        "department",
        "semester",
        "roll_number",
    )

    search_fields = (
        "user__username",
        "user__email",
        "college",
        "department",
    )

    list_filter = (
        "college",
        "department",
        "semester",
    )

    ordering = (
        "user__username",
    )