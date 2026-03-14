from django.contrib import admin
from .models import Task

class Taskadmin(admin.ModelAdmin):
    list_display=('task','is_completed','updated_at')


admin.site.register(Task,Taskadmin)
# Register your models here.
