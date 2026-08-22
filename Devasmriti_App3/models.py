from django.db import models

class Certificate(models.Model):
    certificate_name = models.CharField(max_length=100)
    certificate_email = models.EmailField()
    certificate_pan = models.CharField(max_length=20)
    certificate_address = models.TextField(max_length=500)
    certificate_cause = models.TextField(max_length=500)
    date = models.DateTimeField(auto_now_add=True)
    is_deleted = models.BooleanField(default=False)  # 👈 NEW FIELD

    def __str__(self):
        return self.certificate_name