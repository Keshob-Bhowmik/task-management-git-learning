from django.db.models.signals import post_save, pre_save, m2m_changed, post_delete
from django.dispatch import receiver
from django.core.mail import send_mail
from tasks.models import Task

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
    assigned_mails = [emp.email for emp in instance.assigned_to.all()]
    if action == 'post_add':
        send_mail(
            "Assigned Task",
            f"You are assigned to {instance.tilte}",
            "kbbhowmikmontu@gmail.com",
            assigned_mails
        )
@receiver(post_delete, sender=Task)
def delete_associated_details(sender, instance, **kwargs):
    if hasattr(instance, 'details'):   # safe check
        instance.details.delete()
        print("Deleted Successfully")
