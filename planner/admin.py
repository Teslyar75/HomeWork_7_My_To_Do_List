from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'time', 'category', 'completed', 'created_at']
    list_filter = ['category', 'completed', 'created_at']
    search_fields = ['title']
    list_editable = ['completed']
    ordering = ['time']
