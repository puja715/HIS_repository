from django.core.mail import send_mail
from django.conf import settings


def send_registration_notice(citizen,application):
    subject = 'Your Application has registered successfully'
    message =f""" 
Hello {citizen.first_name},
your application has been registered successfully. 

Application_number:{application.app_no}
We will give you further details about your application. 

Regards,
welfare Department 
"""
    send_mail(
        subject,
        message,
        settings.EMAIL_HOST_USER,
        [citizen.email],
        fail_silently=False,
    )
