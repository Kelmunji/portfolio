import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import current_app

def send_email(to_email, subject, body):
    """Send email using SMTP configuration"""
    try:
        msg = MIMEMultipart()
        msg['From'] = current_app.config['MAIL_DEFAULT_SENDER']
        msg['To'] = to_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(body, 'plain'))
        
        server = smtplib.SMTP(
            current_app.config['MAIL_SERVER'], 
            current_app.config['MAIL_PORT']
        )
        server.starttls()
        server.login(
            current_app.config['MAIL_USERNAME'], 
            current_app.config['MAIL_PASSWORD']
        )
        text = msg.as_string()
        server.sendmail(
            current_app.config['MAIL_DEFAULT_SENDER'], 
            to_email, 
            text
        )
        server.quit()
        return True
    except Exception as e:
        current_app.logger.error(f"Failed to send email: {str(e)}")
        return False

def send_contact_notification(name, email, message):
    """Send notification about new contact form submission"""
    subject = f"New Contact Form Submission from {name}"
    body = f"""
    You have received a new message from your portfolio website:
    
    Name: {name}
    Email: {email}
    
    Message:
    {message}
    """
    
    # Send to your own email
    return send_email(
        current_app.config['MAIL_DEFAULT_SENDER'], 
        subject, 
        body
    )