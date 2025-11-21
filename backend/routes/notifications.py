from flask import current_app
from flask_mail import Message
from models import Application, Job, User

def send_application_email(app_id):
    app_obj = Application.query.get(app_id)
    if not app_obj:
        return
    job = app_obj.job
    employer = job.employer
    msg = Message('New Application', sender='noreply@jobportal.com', recipients=[employer.email])
    msg.body = f'New application for {job.title} from {app_obj.seeker.email}. Note: {app_obj.note}'
    mail = current_app.extensions['mail']
    with current_app.app_context():
        mail.send(msg)