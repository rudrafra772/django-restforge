from django.core.mail import send_mail, EmailMessage, EmailMultiAlternatives
from django.conf import settings
from django.template.loader import render_to_string

def send_mail(email, subject, message=None, template=None, context=None):
    try:

        if not template:
            mail = EmailMessage(
                subject=subject,
                body=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[email],
            )

        else:
            mail = EmailMultiAlternatives(
                subject=subject,
                body=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[email],
            )
            if context is None:
                context = {} 
            html_message = render_to_string(template, context)
            mail.attach_alternative(html_message, "text/html")

        mail.send()
    except Exception as e:
        raise Exception(f"Error in send mail: {e}")