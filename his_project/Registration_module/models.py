from django.db import models
from users.models import User
from plans_app.models import Plan

# Create your models here.




class Citizen(models.Model):

    GENDER_CHOICES = (
        ('MALE', 'Male'),
        ('FEMALE', 'Female'),
        ('OTHERS', 'Others'),
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    dob = models.DateField()
    age = models.IntegerField(default=0)

    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    state = models.CharField(max_length=100)

    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    # Eligibility fields
    income = models.IntegerField(default=0)
    property_limit = models.IntegerField(default=0)
    children_count = models.IntegerField(default=0)

    # Who registered
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="citizens"
    )

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.first_name


class Application(models.Model):

    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    app_no = models.CharField(
        max_length=20,
        unique=True,
        blank=True
    )

    citizen = models.ForeignKey(
        Citizen,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    plan = models.ForeignKey(
        Plan,
        on_delete=models.CASCADE
    )

    caseworker = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        unique_together = ['citizen', 'plan']

    def save(self, *args, **kwargs):

        if not self.app_no:

            last = Application.objects.aggregate(
                max_id=models.Max('id')
            )['max_id']

            if last:
                last_id = last + 1
            else:
                last_id = 1

            self.app_no = f"APP{str(last_id).zfill(5)}"

        super().save(*args, **kwargs)


    def __str__(self):
        return self.app_no
