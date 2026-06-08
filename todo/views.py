from django.shortcuts import redirect, render
from django.http import Http404, HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Task
from .forms import TaskForm, LoginForm

@login_required(login_url='todo:login')
def index_view(request):
    query = request.GET.get('q', '')
    tasks_list = Task.objects.all().order_by('-created_at')
    
    if query:
        tasks_list = tasks_list.filter(
            Q(title__icontains=query) | 
            Q(description__icontains=query)
        )
        
    user_agent = request.META.get('HTTP_USER_AGENT', '').lower()
    is_mobile = 'mobi' in user_agent or 'android' in user_agent or 'iphone' in user_agent
    default_per_page = '20' if is_mobile else '10'
    
    per_page = request.GET.get('per_page', default_per_page)
    try:
        per_page = int(per_page)
        if per_page not in [3, 10, 20, 25, 50, 100]:
            per_page = int(default_per_page)
    except ValueError:
        per_page = int(default_per_page)

    paginator = Paginator(tasks_list, per_page)
    page_number = request.GET.get('page')
    
    is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.GET.get('ajax') == '1'
    
    if is_ajax:
        import time
        time.sleep(0.7)
        
        if page_number:
            try:
                if int(page_number) > paginator.num_pages:
                    return HttpResponse('')
            except ValueError:
                pass
                
        tasks = paginator.get_page(page_number)
        return render(request, 'todo/partials/task_rows.html', {'tasks': tasks})

    tasks = paginator.get_page(page_number)
    page_range = paginator.get_elided_page_range(number=tasks.number, on_each_side=1, on_ends=1)

    context = {
        'tasks': tasks,
        'query': query,
        'page_range': page_range,
        'per_page': per_page,
    }

    return render(request, 'todo/index.html', context)

@login_required(login_url='todo:login')
def detail_view(request, task_id):
    try:
        task = Task.objects.get(pk=task_id)
        context = {
            'task': task
        }

    except Task.DoesNotExist:
        raise Http404("Task does not exist")
    return render(request, 'todo/detail.html', context)

@login_required(login_url='todo:login')
def create_view(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Sukses Menambahkan Task Baru!")
            return redirect('todo:index')
        
        return render(request, 'todo/form.html', {'form': form})
        
    else:
        form = TaskForm()
        return render(request, 'todo/form.html', {'form': form})
    
@login_required(login_url='todo:login')
def update_view(request, task_id):
    try:
        task = Task.objects.get(pk=task_id)
    except Task.DoesNotExist:
        raise Http404("Task does not exist")
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, "Sukses Mengubah Task!")
            return redirect('todo:index')
        
        return render(request, 'todo/form.html', {'form': form})
        
    else:
        form = TaskForm(instance=task)
        return render(request, 'todo/form.html', {'form': form})
    
@login_required(login_url='todo:login')
def delete_view(request, task_id):
    try:
        task = Task.objects.get(pk=task_id)
    except Task.DoesNotExist:
        raise Http404("Task does not exist")
    
    if request.method == 'POST':
        task.delete()
        messages.success(request, "Sukses Menghapus Task!")
        return redirect('todo:index')
    
    else:
        context = {
            'task': task
        }
        return render(request, 'todo/detail.html', context)
    
def login_view(request):
    if request.user.is_authenticated:
        return redirect('todo:index')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, "Sukses Login!")
                return redirect('todo:index')
            else:
                messages.error(request, "Username atau password salah!")
                context = {'form': form}
                return render(request, 'todo/login.html', context)
    else:
        form = LoginForm()
    
    context = {'form': form}
    return render(request, 'todo/login.html', context)

def logout_view(request):
    logout(request)
    messages.success(request, "Anda telah logout!")
    return redirect('todo:login')