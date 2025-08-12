from django.shortcuts import render, redirect
from django.http import HttpResponse
from tasks.forms import TaskForm, TaskModelForm, TaskDetailModelForm
from tasks.models import Employee, Task, Task_details
from django.db.models import Q, Count
from django.contrib import messages
# Create your views here.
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
def user_dashboard(request):
    return render(request, "dashboard/userDash.html")
def test(request):
    context = {
        "name" : ['keshob', 'topa', 'joyonti', 'shopna'],
        "age" : 25
    }
    return render(request, "test.html", context)


def create_task(request):
    employees = Employee.objects.all()
    task_form = TaskModelForm()
    task_details_form= TaskDetailModelForm()

    if request.method == "POST":
        task_form = TaskModelForm(request.POST)
        task_details_form= TaskDetailModelForm(request.POST)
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
def update_task(request, id):
    # employees = Employee.objects.all()
    task = Task.objects.get(id=id)
    task_form = TaskModelForm(instance=task)
    if task.details:
        task_details_form= TaskDetailModelForm(instance=task.details)

    if request.method == "POST":
        task_form = TaskModelForm(request.POST, instance=task)
        task_details_form= TaskDetailModelForm(request.POST, instance=task.details)
        if task_form.is_valid() and task_details_form.is_valid():
            """ For Django Model Form """
            task = task_form.save()
            task_detail = task_details_form.save(commit=False)
            task_detail.task= task
            task_detail.save()
            messages.success(request,"Task updated successfully")
            return redirect('update-task', id)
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

def delete_task(request, id):
    if request.method == 'POST':
        task = Task.objects.get(id=id)
        task.delete()
        messages.success(request, "Task deleted successfully")
        return redirect('manager-dashboard')
    else:
        messages.success(request, "Something went wrong!")
        return redirect('manager-dashboard')

def view_task(request):
    #retrive all the tasks
    tasks = Task.objects.all()
    #retrive specific task
    task3 = Task.objects.get(id=21)
    return render(request, "show_task.html", {"tasks": tasks, "task3": task3})