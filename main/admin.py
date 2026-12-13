
from django.contrib import admin
from .models import Inquiry, Project, Task, Testimonial


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'email',
        'phone',
        'service',
        'created_at'
    )
    search_fields = ('name', 'email')
    list_filter = ('service', 'created_at')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'project_name',
        'client_name',
        'location',
        'status',
        'progress',
        'created_at'
    )
    search_fields = ('project_name', 'client_name')
    list_filter = ('status', 'created_at')


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'task_name',
        'project',
        'assigned_to',
        'due_date',
        'status'
    )
    search_fields = ('task_name', 'assigned_to')
    list_filter = ('status', 'due_date')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = (
        'customer_name',
        'rating',
        'is_active',
        'created_at'
    )
    search_fields = ('customer_name', 'review')
    list_filter = ('rating', 'is_active')
    list_editable = ('rating', 'is_active')
    ordering = ('-created_at',)
