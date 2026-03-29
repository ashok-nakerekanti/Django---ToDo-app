from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Task
from .forms import UserRegistrationForm, UserLoginForm, TaskForm


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegistrationForm()
    
    context = {'form': form}
    return render(request, 'register.html', context)


def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    
    context = {'form': form}
    return render(request, 'login.html', context)


def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


@login_required(login_url='login')
def addTask(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, 'Task added successfully!')
            return redirect('home')
    return redirect('home')


@login_required(login_url='login')
def mark_as_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    # Authorization check: only the task owner can mark it as done
    if task.user != request.user:
        messages.error(request, 'You do not have permission to modify this task.')
        return redirect('home')
    
    task.is_completed = True
    task.save()
    messages.success(request, 'Task marked as done!')
    return redirect('home')


@login_required(login_url='login')
def mark_as_undone(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    # Authorization check: only the task owner can mark it as undone
    if task.user != request.user:
        messages.error(request, 'You do not have permission to modify this task.')
        return redirect('home')
    
    task.is_completed = False
    task.save()
    messages.success(request, 'Task marked as undone!')
    return redirect('home')


@login_required(login_url='login')
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    # Authorization check: only the task owner can edit it
    if task.user != request.user:
        messages.error(request, 'You do not have permission to edit this task.')
        return redirect('home')
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('home')
    else:
        form = TaskForm(instance=task)
    
    context = {'task': task, 'form': form}
    return render(request, "edit_task.html", context)


@login_required(login_url='login')
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    
    # Authorization check: only the task owner can delete it
    if task.user != request.user:
        messages.error(request, 'You do not have permission to delete this task.')
        return redirect('home')
    
    task.delete()
    messages.success(request, 'Task deleted successfully!')
    return redirect('home')