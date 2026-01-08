from flask_mail import Message
from flask_mail import Mail
from flask import current_app

mail = Mail()

def send_calendar_email(to, ics):
    msg = Message("Calendar Update", sender=current_app.config["MAIL_USERNAME"], recipients=[to])
    msg.body = "Calendar updated"
    msg.attach("event.ics", "text/calendar", ics)
    mail.send(msg)
