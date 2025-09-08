import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Your email credentials
EMAIL_ADDRESS = "sathv4486@gmail.com"  # Replace with your Gmail address
EMAIL_PASSWORD = "uaaq rigf vmte rdjo"  # Your app-specific password from Google

def send_email(to_email, subject, body):
    try:
        # Create the email
        msg = MIMEMultipart()
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        print(f"Attempting to send email to {to_email}...")

        # Set up the server and send the email
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()

        print(f"Email sent successfully to {to_email}.")

    except smtplib.SMTPAuthenticationError:
        print("SMTP Authentication Error: Check your email or password.")
    except smtplib.SMTPException as e:
        print(f"SMTP Error: {e}")
    except Exception as e:
        print(f"Error while sending email: {e}")
