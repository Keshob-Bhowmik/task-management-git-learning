from django.contrib import admin
from tasks.models import Task, Task_details, Employee, Project

# Register your models here.
admin.site.register(Task)
admin.site.register(Task_details)
admin.site.register(Employee)
admin.site.register(Project)
