from django.urls import path
from .views import employee_dashboard, manager_dashboard,create_task, view_task, update_task, delete_task, task_details, dashboard
urlpatterns=[
    path("user-dashboard/",  employee_dashboard, name='user-dashboard'),
    path("manager-dashboard/", manager_dashboard, name='manager-dashboard'),
    path("create-task/", create_task, name='create-task'),
    path("show-task/", view_task),
    path("task-details/<int:task_id>/", task_details, name='task_details'),
    path("update-task/<int:id>/", update_task, name='update-task'),
    path('delete-task/<int:id>/', delete_task, name='delete-task'),
    path('dashboard/', dashboard, name='dashboard')
]