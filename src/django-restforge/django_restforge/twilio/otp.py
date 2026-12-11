from twilio.rest import Client
from django.conf import settings
from decouple import config

client = Client(config("TWILIO_ACCOUNT_SID"), config("TWILIO_AUTH_TOKEN"))

def send_otp(phone_number):
    """Send OTP using Twilio Verify"""
    verification = client.verify.v2.services(config("TWILIO_VERIFY_SERVICE_SID")) \
        .verifications.create(to=phone_number, channel="sms")
    return verification.status  # Should return 'pending'

def verify_otp(phone_number, otp):
    """Verify OTP using Twilio Verify"""
    verification_check = client.verify.v2.services(config("TWILIO_VERIFY_SERVICE_SID")) \
        .verification_checks.create(to=phone_number, code=otp)
    return verification_check.status  # Should return 'approved' if OTP is correct
