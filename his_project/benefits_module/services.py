from django.utils import timezone
from .models import Benefit


def release_benefit(application):
    plan = application.plan

    if plan.plan_name == "SNAP":
        amount = 5000
    elif plan.plan_name == "CCAP":
        amount = 3000
    elif plan.plan_name == "MEDICAID":
        amount = 8000
    else:
        amount = 2000

    benefit = Benefit.objects.create(
        application=application,
        amount=amount,
        payment_status="PAID",
        paid_on=timezone.now()
    )

    return benefit
