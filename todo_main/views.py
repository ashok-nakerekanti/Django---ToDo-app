from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from todo.models import Task
from todo.forms import TaskForm

@login_required(login_url='login')
def home(request):
    # Filter tasks by the logged-in user
    tasks = Task.objects.filter(user=request.user, is_completed=False).order_by('-updated_at')
    completed_tasks = Task.objects.filter(user=request.user, is_completed=True).order_by('-updated_at')
    
    form = TaskForm()
    
    context = {
        'tasks': tasks,
        'completed_tasks': completed_tasks,
        'form': form
    }
    
    return render(request, 'home.html', context)