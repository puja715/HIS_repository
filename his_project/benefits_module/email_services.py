from django.core.mail import send_mail
from django.conf import settings


def send_payment_mail(citizen_email, name, app_no, amount):

    subject = "HIS Benefit Payment Approved"

    message = f"""
Dear {name},

Congratulations!

Your application {app_no} has been approved.

Amount Credited: ₹{amount}

Thank you,
HIS Department
Government of India
"""

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [citizen_email],
        fail_silently=False
    )
