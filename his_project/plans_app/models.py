from django.db import models

class Plan(models.Model):

    PLAN_CHOICES = (
        ('SNAP', 'SNAP'),
        ('CCAP', 'CCAP'),
        ('MEDICAID', 'Medicaid'),
        ('MEDICARE', 'Medicare'),
        ('QHP', 'QHP'),
    )

    plan_name = models.CharField(
        max_length=50,
        choices=PLAN_CHOICES,
        unique=True
    )

    description = models.CharField(max_length=200)

    income = models.IntegerField()
    property_limit = models.IntegerField()

    age = models.IntegerField()

    min_children = models.IntegerField()

    status = models.BooleanField(default=True)

    def __str__(self):
        return self.plan_name
