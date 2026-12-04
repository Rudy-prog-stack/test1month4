from django.shortcuts import render

from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm



def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')

    return render(request, 'base.html', {
        'tasks': tasks
    })



def task_detail(request, id):
    task = get_object_or_404(Task, id=id)

    return render(request, 'detail.html', {
        'task': task
    })



def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()

    return render(request, 'form.html', {
        'form': form
    })



def task_toggle(request, id):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=id)
        task.is_completed = not task.is_completed
        task.save()

    return redirect('task_list')

