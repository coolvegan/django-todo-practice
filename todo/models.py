from django.db import models
from django.utils import timezone
# Create your models her
#


class Todo(models.Model):
    title = models.CharField(max_length=100)
    details = models.TextField()
    date = models.DateTimeField(default=timezone.now)
    objects = models.Manager()

    def __str__(self):
        return str(self.title)
        # if self.title else "Unbekannte Aufgabe"
