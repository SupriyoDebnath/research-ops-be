from django.db import models

class Organization(models.Model):
    title = models.CharField(max_length=100)
    owner = models.CharField(max_length=100)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - owned by {self.owner}"
