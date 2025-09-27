import imaplib
import email
from email.header import decode_header

# Connect to IMAP server
def fetch_emails(username, password, server='mail.example.com', port=993):
    try:
        # Connect and login
        mail = imaplib.IMAP4_SSL(server, port)
        mail.login(username, password)
        mail.select('INBOX')
        
        # Search for all emails
        _, message_numbers = mail.search(None, 'ALL')
        
        for num in message_numbers[0].split():
            _, msg_data = mail.fetch(num, '(RFC822)')
            email_body = msg_data[0][1]
            msg = email.message_from_bytes(email_body)
            
            # Decode subject
            subject, encoding = decode_header(msg['subject'])[0]
            if isinstance(subject, bytes):
                subject = subject.decode(encoding or 'utf-8')
            print(f"Subject: {subject}")
            
            # Parse body
            if msg.is_multipart():
                for part in msg.walk():
                    if part.get_content_type() == 'text/plain':
                        print(f"Body: {part.get_payload(decode=True).decode()}")
        mail.logout()
    except Exception as e:
        print(f"Error fetching emails: {e}")

# Example usage
if __name__ == "__main__":
    fetch_emails('user@example.com', 'your-password')