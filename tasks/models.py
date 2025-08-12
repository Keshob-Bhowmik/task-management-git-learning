from django.db import models
from django.db.models.signals import post_save, pre_save, m2m_changed, post_delete
from django.dispatch import receiver
from django.core.mail import send_mail
# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    email_id = models.EmailField(unique=True)
    def __str__(self):
        return self.name

class Task(models.Model):
    STATUS_CHOICES = [
        ("PENDING", 'Pending'),
        ("IN_PROGRESS", "In Progress"),
        ("Completed", "Completed")
    ]
    project = models.ForeignKey("Project", on_delete=models.CASCADE, default=1)
    assigned_to = models.ManyToManyField(Employee, related_name='tasks')
    tilte = models.CharField(max_length=250)
    description = models.TextField()
    due_date = models.DateTimeField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDING')
    is_completed = models.BooleanField(default=False)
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
    
# @receiver(post_save, sender=Task)
# def notify_task_creation(sender, instance, created, **kwargs):
#     print('sender', sender)
#     print('instance', instance)
#     print(kwargs)
#     print('created', created)
#     if created:
#         instance.is_completed = True
#         instance.save()

# @receiver(pre_save, sender=Task)
# def notify_task_creation(sender, instance, **kwargs):
#     print('sender', sender)
#     print('instance', instance)
#     print(kwargs)
#     instance.is_completed = True
@receiver(m2m_changed, sender=Task.assigned_to.through)
def notify_employee_when_assigned(sender, instance, action, **kwargs):
    assigned_mails = [emp.email_id for emp in instance.assigned_to.all()]
    if action == 'post_add':
        send_mail(
            "Assigned Task",
            f"You are assigned to {instance.tilte}",
            "kbbhowmikmontu@gmail.com",
            assigned_mails
        )
@receiver(post_delete, sender=Task)
def delete_associated_details(sender, instance, **kwargs):
    if instance.details:
        print(instance)
        instance.details.delete() #jesomoy model to model on_delete cascade thakbe tokhon eita kaj korbe na
        print("Deleted Successfully")