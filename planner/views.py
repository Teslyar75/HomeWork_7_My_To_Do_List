from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Task
from .forms import TaskForm


def task_list(request):
    """
    Представлення для відображення списку завдань на день.
    Отримує завдання з бази даних та групує їх за категоріями.
    """
    # Отримуємо всі завдання з бази даних
    tasks = Task.objects.all()
    
    # Групуємо завдання за категоріями
    tasks_by_category = {}
    for task in tasks:
        category = task.get_category_display()  # Отримуємо читабельну назву категорії
        if category not in tasks_by_category:
            tasks_by_category[category] = []
        tasks_by_category[category].append(task)
    
    context = {
        'tasks_by_category': tasks_by_category,
        'total_tasks': tasks.count(),
        'completed_tasks': tasks.filter(completed=True).count()
    }
    
    return render(request, 'planner/task_list.html', context)


def task_create(request):
    """
    Представлення для створення нового завдання.
    """
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Завдання успішно створено!')
            return redirect('planner:task_list')
    else:
        form = TaskForm()
    
    context = {
        'form': form,
        'title': 'Створити завдання'
    }
    return render(request, 'planner/task_form.html', context)


def task_edit(request, pk):
    """
    Представлення для редагування існуючого завдання.
    """
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Завдання успішно оновлено!')
            return redirect('planner:task_list')
    else:
        form = TaskForm(instance=task)
    
    context = {
        'form': form,
        'title': 'Редагувати завдання',
        'task': task
    }
    return render(request, 'planner/task_form.html', context)


def task_delete(request, pk):
    """
    Представлення для видалення завдання.
    """
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Завдання успішно видалено!')
        return redirect('planner:task_list')
    
    context = {
        'task': task
    }
    return render(request, 'planner/task_confirm_delete.html', context)


def task_toggle(request, pk):
    """
    Представлення для зміни статусу виконання завдання.
    """
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    
    status = 'виконаним' if task.completed else 'невиконаним'
    messages.success(request, f'Завдання "{task.title}" позначено як {status}!')
    
    return redirect('planner:task_list')
