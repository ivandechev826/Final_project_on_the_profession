from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Photo


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['email', 'username', 'first_name', 'last_name', 'age', 'city', 'status']
    list_filter = ['gender', 'status', 'city']
    search_fields = ['email', 'username', 'first_name', 'last_name']

    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительная информация', {
            'fields': ('middle_name', 'gender', 'age', 'city', 'hobbies', 'status', 'likes_count', 'is_profile_public')
        }),
    )


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ['user', 'is_main', 'uploaded_at']
    list_filter = ['is_main', 'uploaded_at']
    search_fields = ['user__username', 'user__email']
