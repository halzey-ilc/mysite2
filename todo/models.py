from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    """Класс-модель Task — показывает применение ООП: класс, атрибуты, методы."""
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {'Done' if self.completed else 'Todo'}"

    class Meta:
        ordering = ['-created_at']
