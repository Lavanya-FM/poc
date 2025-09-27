import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Attachment, FileContent, FileName, FileType, Disposition
from dotenv import load_dotenv
import base64

# Load environment variables
load_dotenv()

# Configure SendGrid
sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))

# Send email with attachment
def send_email(to_email, subject, body, attachment_path=None):
    message = Mail(
        from_email='your-email@example.com',
        to_emails=to_email,
        subject=subject,
        plain_text_content=body
    )
    
    if attachment_path:
        with open(attachment_path, 'rb') as f:
            data = f.read()
        encoded = base64.b64encode(data).decode()
        attachment = Attachment(
            FileContent(encoded),
            FileName(os.path.basename(attachment_path)),
            FileType('application/pdf'),
            Disposition('attachment')
        )
        message.attachment = attachment
    
    try:
        response = sg.send(message)
        print(f"Email sent! Status: {response.status_code}")
    except Exception as e:
        print(f"Error sending email: {e}")

# Example usage
if __name__ == "__main__":
    send_email(
        to_email='recipient@example.com',
        subject='Test Email',
        body='This is a test email with an attachment.',
        attachment_path='attachments/sample.pdf'
    )