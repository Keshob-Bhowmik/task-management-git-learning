from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Task(models.Model):
    STATUS_CHOICES = [
        ("PENDING", 'Pending'),
        ("IN_PROGRESS", "In Progress"),
        ("Completed", "Completed")
    ]
    project = models.ForeignKey("Project", on_delete=models.CASCADE, default=1)
    # assigned_to = models.ManyToManyField(Employee, related_name='tasks')
    assigned_to = models.ManyToManyField(User, related_name='tasks')
    tilte = models.CharField(max_length=250)
    description = models.TextField()
    due_date = models.DateTimeField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.tilte

class Task_details(models.Model):
    HIGH = 'H'
    MEDIUM = 'M'
    LOW = 'L'
    PRIORITY_OPTIONS = (
        (HIGH, 'High'),
        (MEDIUM, 'Medium',),
        (LOW, 'Low')
    )
    asset = models.ImageField(upload_to='tasks_asset', blank=True, null=True, default='tasks_asset/default.jpeg')
    task = models.OneToOneField(Task, on_delete=models.CASCADE, related_name='details')

    # assigned_to = models.CharField(max_length=200)
    priority = models.CharField(max_length=1, choices=PRIORITY_OPTIONS, default=LOW)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Details from Task {self.task.tilte}"

class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    start_date = models.DateField()

    def __str__(self):
        return self.name
    
