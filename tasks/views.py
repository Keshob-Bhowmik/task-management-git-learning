from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from tasks.forms import TaskForm, TaskModelForm, TaskDetailModelForm
from tasks.models import  Task, Task_details
from django.db.models import Q, Count
from django.contrib import messages
from users.views import is_admin
from django.contrib.auth.decorators import login_required, user_passes_test, permission_required
# Create your views here.

#Testing is manager
def is_manager(user):
    return user.groups.filter(name='Manager').exists()


#Testing is employee
def is_employee(user):
    return user.groups.filter(name='Employee')

login_required
@permission_required("tasks.view_task", login_url='no_permission')
def manager_dashboard(request):
    
    # print(type)

    
    # total_task = tasks.count()
    # pending_task = Task.objects.filter(status='PENDING').count()
    # in_progress_task = Task.objects.filter(status='IN_PROGRESS').count()
    # completed_task = Task.objects.filter(status='Completed').count()

    type = request.GET.get('type','all')
    counts = Task.objects.aggregate(
        total_task = Count('id'),
        pending_task = Count('id', filter=Q(status='PENDING')),
        in_progress_task = Count('id', filter=Q(status='IN_PROGRESS')),
        completed_task = Count('id', filter=Q(status='Completed'))

    )
    
    base_query = Task.objects.select_related('details').prefetch_related('assigned_to')

    if type=='completed':
        tasks = base_query.filter(status='Completed')
    elif type=='IN_PROGRESS':
        tasks = base_query.filter(status='IN_PROGRESS')
    elif type=='PENDING':
        tasks=base_query.filter(status='PENDING')
    elif type=='Total':
        tasks=base_query.all()
    elif type=='all':
        tasks=base_query.all()

    context ={
        "tasks" : tasks,
        "counts" : counts
    }
    return render(request, "dashboard/managerDash.html", context)

@user_passes_test(is_employee, login_url='no_permission')
def employee_dashboard(request):
    return render(request, "dashboard/userDash.html")


@login_required
@permission_required("tasks.add_task", login_url='no_permission')
def create_task(request):
    task_form = TaskModelForm()
    task_details_form= TaskDetailModelForm()

    if request.method == "POST":
        task_form = TaskModelForm(request.POST)
        task_details_form= TaskDetailModelForm(request.POST, request.FILES)
        if task_form.is_valid() and task_details_form.is_valid():
            """ For Django Model Form """
            task = task_form.save()
            task_detail = task_details_form.save(commit=False)
            task_detail.task= task
            task_detail.save()
            messages.success(request,"Task created successfully")
            return redirect('create-task')
            ''' For Django Form '''
            # data = form.cleaned_data
            # title = data.get('title')
            # description = data.get('description')
            # due_date = data.get('due_date')
            # assigned_to = data.get('assigned_to')
            # task = Task.objects.create(tilte = title, description = description, due_date=due_date)
            # for emp_id in assigned_to:
            #     employee = Employee.objects.get(id=emp_id)
            #     task.assigned_to.add(employee)
        # return HttpResponse("task added successfully")
    context = {
        "task_form" : task_form,
        "task_details_form" : task_details_form
    }
    return render(request, "create_task.html", context)


@login_required
@permission_required("tasks.change_task", login_url='no_permission')
def update_task(request, id):
    task = get_object_or_404(Task, id=id)
    task_form = TaskModelForm(instance=task)
    if hasattr(task, "details"):
        task_details_form = TaskDetailModelForm(instance=task.details)
    else:
        task_details_form = TaskDetailModelForm()
    if request.method == "POST":
        task_form = TaskModelForm(request.POST, instance=task)
        if hasattr(task, "details"):
            task_details_form = TaskDetailModelForm(request.POST, instance=task.details)
        else:
            task_details_form = TaskDetailModelForm(request.POST)
        if task_form.is_valid() and task_details_form.is_valid():
            task = task_form.save()
            task_detail = task_details_form.save(commit=False)
            task_detail.task = task
            task_detail.save()
            messages.success(request, "Task updated successfully")
            return redirect('update-task', id)
    context = {
        "task_form": task_form,
        "task_details_form": task_details_form
    }
    return render(request, "create_task.html", context)


@login_required
@permission_required("tasks.delete_task", login_url='no_permission')
def delete_task(request, id):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=id)
        task.delete()
        messages.success(request, "Task deleted successfully")
        return redirect('manager-dashboard')
    else:
        messages.error(request, "Something went wrong!")
        return redirect('manager-dashboard')



@login_required
@permission_required("tasks.view_task", login_url='no_permission')
def view_task(request):
    tasks = Task.objects.all()
    task3 = Task.objects.get(id=21)
    return render(request, "show_task.html", {"tasks": tasks, "task3": task3})


@login_required
@permission_required("tasks.view_task", login_url='no_permission')
def task_details(request, task_id):
    task = Task.objects.get(id=task_id)
    status_choices = Task.STATUS_CHOICES
    if request.method == 'POST':
        selected_status = request.POST.get('task_status')
        task.status = selected_status
        task.save()
        return redirect('task_details', task.id)
    return render(request, 'task_details.html', {'task': task, 'status_choices' : status_choices})

@login_required
def dashboard(request):
    if is_manager(request.user):
        return redirect('manager-dashboard')
    elif is_employee(request.user):
        return redirect('user-dashboard')
    elif is_admin(request.user):
        return redirect('admin_dashboard')
    
    return redirect('no_permission')