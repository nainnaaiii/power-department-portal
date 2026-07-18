from django.db import models


class Notice(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title


class Download(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to="downloads/")
    uploaded_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title
