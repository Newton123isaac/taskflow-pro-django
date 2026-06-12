from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from .models import Task
from .forms import TaskForm
from django.contrib.auth.models import Group
from django.contrib.auth.forms import AuthenticationForm

def home(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    return render(
        request,
        'home.html'
    )

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            if form.is_valid():
                user = form.save()
                group = Group.objects.get(
                    name='User')
                user.groups.add(group)
                return redirect("login")
    else:
        form = RegisterForm()

    return render(
        request,
        "registration/register.html",
        {"form": form}
    )


@login_required
def dashboard(request):

    tasks = Task.objects.filter(
        user=request.user
    )

    completed_tasks = tasks.filter(
        completed=True
    ).count()

    pending_tasks = tasks.filter(
        completed=False
    ).count()

    return render(
        request,
        'dashboard.html',
        {
            'tasks': tasks,
            'completed_tasks': completed_tasks,
            'pending_tasks': pending_tasks,
            'total_tasks': tasks.count()
        }
    )
@login_required
def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            print("task saved sucessfully")

            return redirect('dashboard')
        else:
            print(form.errors)
    else:
        form = TaskForm()

    return render(
        request,
        'create_task.html',
        {'form': form}
    )

@login_required
def complete_task(request, task_id):
    task = Task.objects.get(
        id=task_id,
        user=request.user)
    task.completed = True
    task.save()

    return redirect('dashboard')

@login_required
def delete_task(request, task_id):
    task = Task.objects.get(
    id=task_id,
    user=request.user)
    
    task.delete()

    return redirect('dashboard')

    
