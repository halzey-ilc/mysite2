from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm

@login_required
def index(request):
    # Показываем только задачи текущего пользователя
    tasks = Task.objects.filter(owner=request.user)
    return render(request, 'todo/index.html', {'tasks': tasks})

@login_required
def task_create(request):
    form = TaskForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        task: Task = form.save(commit=False)
        task.owner = request.user
        task.save()
        return redirect('todo:index')
    return render(request, 'todo/task_create.html', {'form': form})

@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('todo:index')
    return render(request, 'todo/task_update.html', {'form': form, 'task': task})

@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('todo:index')
    return render(request, 'todo/task_delete_confirm.html', {'task': task})

@login_required
def toggle_complete(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('todo:index')
