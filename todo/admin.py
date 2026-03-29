from django.contrib import admin
from .models import Task


class TaskAdmin(admin.ModelAdmin):
    list_display = ('task', 'user', 'is_completed', 'created_at', 'updated_at')
    list_filter = ('is_completed', 'user', 'created_at')
    search_fields = ('task', 'user__username')
    readonly_fields = ('created_at', 'updated_at', 'user')
    ordering = ('-updated_at',)

    def save_model(self, request, obj, form, change):
        """Automatically set the user to the current admin user"""
        if not change:  # Only set user on creation, not on edit
            obj.user = request.user
        super().save_model(request, obj, form, change)

    def get_queryset(self, request):
        """Filter tasks to show only user's own tasks unless superuser"""
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            # Regular staff can only see their own tasks
            qs = qs.filter(user=request.user)
        return qs


admin.site.register(Task, TaskAdmin)
