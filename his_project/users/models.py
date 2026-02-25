from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class User(AbstractUser):

    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('CASEWORKER', 'CaseWorker'),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='CASEWORKER'
    )

    def save(self, *args, **kwargs):

        if self.is_superuser:
            self.role = 'ADMIN'

        super().save(*args, **kwargs)


class CaseWorkerProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='caseworker_profile'
    )

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    gender = models.CharField(max_length=10)
    dob = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)
