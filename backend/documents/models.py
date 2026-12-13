from django.db import models

class Document(models.Model):

    title = models.CharField(max_length=255)

    file = models.FileField(upload_to='documents/')

    uploaded_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=50,
        default='Uploaded'
    )

    extracted_text = models.TextField(blank=True, default="")

    def __str__(self):
        return self.title