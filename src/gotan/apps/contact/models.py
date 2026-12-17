from django.db import models


class ContactFormSubmission(models.Model):
    form_name = models.CharField(max_length=200)
    timestamp = models.DateTimeField(auto_now_add=True)
    name = models.CharField(max_length=500)
    email = models.EmailField(max_length=400)
    has_attachments = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.form_name} ({self.timestamp})'
