from django.contrib import admin
from .models import ProfileResource, StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'department',
        'created_at',
        'updated_at',
    )
    search_fields = (
        'user__username',
        'user__email',
        'department',
        'skills_to_teach',
        'skills_to_learn',
    )
    list_filter = ('department', 'created_at')
    list_select_related = ('user',)


@admin.register(ProfileResource)
class ProfileResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'resource_type', 'uploaded_at')
    search_fields = ('title', 'user__username', 'user__email')
    list_filter = ('resource_type', 'uploaded_at')
    list_select_related = ('user',)
