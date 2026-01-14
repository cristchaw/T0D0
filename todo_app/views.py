from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TodoForm
from django.utils import timezone
from django.contrib.auth import authenticate, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login

@login_required
def index(request):
    task_type = request.GET.get('task_type')
    if task_type:
        if task_type == 'personal':
            tasks = Task.objects.filter(user=request.user, task_type='personal').order_by('-priority', 'due_date', '-created_at')
        elif task_type == 'company':
            tasks = Task.objects.filter(task_type='company').order_by('-priority', 'due_date', '-created_at')
        
        form = TodoForm()
        context = {
            'tasks': tasks,
            'form': form,
            'task_type': task_type,
        }
        return render(request, 'task_list.html', context)
    
    return render(request, 'choose_task_type.html')

def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = TodoForm(instance=task)
    return render(request, 'todo_app/edit_task.html', {'form': form, 'task': task})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def custom_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, 'Nama pengguna atau kata sandi tidak valid')
    return render(request, 'login.html')

@login_required
def delete_account(request):
    if request.method == 'POST':
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, 'Akun Anda telah berhasil dihapus.')
        return redirect('login')
    return render(request, 'delete_acc.html')

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('index')
    return render(request, 'confirm_delete.html', {'task': task})