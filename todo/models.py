from django.utils.translation import gettext_lazy as _
from django.db import models

# Create your models here.

class Task(models.Model):
    
    class TaskStatus(models.TextChoices):
        TODO = 'todo', _('Todo')
        IN_PROGRESS = 'in_progress', _('In Progress')
        CLOSED = 'closed', _('Closed')
        
    class TaskIcon(models.TextChoices):
        GENERAL = 'fas fa-tasks', _('Umum')
        WORK = 'fas fa-briefcase', _('Kerja')
        STUDY = 'fas fa-book', _('Belajar')
        SHOPPING = 'fas fa-shopping-cart', _('Belanja')
        FITNESS = 'fas fa-dumbbell', _('Olahraga')
        CODING = 'fas fa-code', _('Coding')
        HOME = 'fas fa-home', _('Rumah')

    title = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=TaskStatus.choices,
        default=TaskStatus.TODO,
    )
    icon = models.CharField(
        max_length=50,
        choices=TaskIcon.choices,
        default=TaskIcon.GENERAL,
        verbose_name=_('Ikon')
    )
    due_date = models.DateTimeField(
        null=True, 
        blank=True, 
        verbose_name=_('Jadwal Dikerjakan')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tasks'