from twilio.rest import Client
from django.conf import settings
from decouple import config

client = Client(config("TWILIO_ACCOUNT_SID"), config("TWILIO_AUTH_TOKEN"))

def send_email_otp(email):
    """Send an OTP to the user's email using Twilio Verify"""
    verification = client.verify.v2.services(config("TWILIO_VERIFY_SERVICE_SID")) \
        .verifications.create(to=email, channel="email")
    return verification.status  # Returns 'pending'

def verify_email_otp(email, otp):
    """Verify the OTP entered by the user"""
    verification_check = client.verify.v2.services(config("TWILIO_VERIFY_SERVICE_SID")) \
        .verification_checks.create(to=email, code=otp)
    
    return verification_check.status  # Returns 'approved' if correct
