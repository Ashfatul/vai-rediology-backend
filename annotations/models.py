from django.db import models
from django.contrib.auth.models import User

class Image(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='images/')
    name = models.CharField(max_length=255, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.name and self.image:
            self.name = self.image.name
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name or f"Image {self.id}"

class Annotation(models.Model):
    image = models.ForeignKey(Image, on_delete=models.CASCADE, related_name='annotations')
    points = models.JSONField(default=list) # List of dictionaries: [{"x": 100, "y": 150}, ...] or list of lists: [[100, 150], ...]
    label = models.CharField(max_length=100, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Annotation {self.id} for {self.image.name}"
