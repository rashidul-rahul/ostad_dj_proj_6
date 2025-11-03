from django.db import models


class Todo(models.Model):
    title = models.CharField(max_length=220)
    image = models.ImageField(blank=True, null=True, upload_to="asdf/")
    done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
