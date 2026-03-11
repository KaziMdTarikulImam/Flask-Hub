from flask_mail import Message
import os
from flask import current_app
from flask.cli import load_dotenv
from flask_mail import Mail

from utils.models import User


load_dotenv()

# Email Config from .env
EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", 587))
EMAIL_USE_TLS = os.getenv("EMAIL_USE_TLS", "True").lower() in ["true", "1"]
EMAIL_USE_SSL = os.getenv("EMAIL_USE_SSL", "False").lower() in ["true", "1"]
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD")

MAIL_DEFAULT_SENDER = ("NextMailer", EMAIL_HOST_USER)

mail = Mail()

def configure_mail(app):
    app.config.update(
        MAIL_SERVER=EMAIL_HOST,
        MAIL_PORT=EMAIL_PORT,
        MAIL_USE_TLS=EMAIL_USE_TLS,
        MAIL_USE_SSL=EMAIL_USE_SSL,
        MAIL_USERNAME=EMAIL_HOST_USER,
        MAIL_PASSWORD=EMAIL_HOST_PASSWORD,
        MAIL_DEFAULT_SENDER=MAIL_DEFAULT_SENDER,
    )
    mail.init_app(app)

######################### Send Password Email Function #########################
def send_password(email, password):
    configure_mail(current_app)
    user = User.query.filter_by(email=email).first()
    if not user:
        return False

    msg = Message(
        subject="Password Reset",
        recipients=[user.email],
        body = f"Hello {user.name},\n\nYour password is: {password}\n\nPlease keep it secure."
    )

    #msg.body = f"Hello {user.name},\n\nYour password is: {password}\n\nPlease keep it secure."

    try:
        mail.send(msg)
        print(f"Password sent to -> {user.email}")
        return True
    except Exception as e:
        print(f"Failed to send password to -> {user.email}, Error: {e}")
        return False
    
######################### Send Custom Email Function #########################
def send_custom_email(recipient_email, subject, body):
    configure_mail(current_app)

    msg = Message(
        subject=subject,
        recipients=[recipient_email]
    )

    msg.body = body

    try:
        mail.send(msg)
        print(f"Email sent to -> {recipient_email}")
        return True
    except Exception as e:
        print(f"Failed to send email to -> {recipient_email}, Error: {e}")
        return False