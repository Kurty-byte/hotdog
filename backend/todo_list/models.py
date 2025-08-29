from django.db import models

# Create your models here.

class Task(models.Model):
    text = models.CharField(max_length=255)
    done = models.BooleanField(default=False)
    deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True )

    def __str__(self):
        return self.text