from django.db import models
from django.contrib.auth.models import User   # <-- make sure this import is there

class Task(models.Model):
    title = models.CharField(max_length=255)
    completed = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)  # <-- add here

    def __str__(self):
        return self.title
