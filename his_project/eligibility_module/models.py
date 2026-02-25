from django.db import models
from Registration_module.models import Application

# Create your models here.



class Eligibility(models.Model):

    RESULT_CHOICES = (
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
    )

    application = models.OneToOneField(
        Application,
        on_delete=models.CASCADE,
        related_name="eligibility"
    )

    result = models.CharField(
        max_length=20,
        choices=RESULT_CHOICES
    )

    reason = models.TextField()

    checked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.application.app_no} - {self.result}"
