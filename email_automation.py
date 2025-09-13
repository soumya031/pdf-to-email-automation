import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# === Step 1: Load Emails from Excel File ===
excel_file = 'Book1.xlsx'
df = pd.read_excel(excel_file)
print("Columns in Excel:", df.columns.tolist())  # Add this line to debug

# === Step 2: Email Account Settings ===
smtp_server = 'smtp.gmail.com'
smtp_port = 587

sender_email = 'soumyadipsaha743@gmail.com'       # Your email address
sender_password = 'Soumy@0303'     # App password or your email password

# === Step 3: Email Content ===
subject = "Python developer job opportunity. "
body = """\
Hello,

This is an automated message sent by our Email Automation Tool.

Best Regards,
Soumyadip Saha
"""

# === Step 4: Send Emails ===
def send_email(recipient_email):
    message = MIMEMultipart()
    message['From'] = sender_email
    message['To'] = recipient_email
    message['Subject'] = subject
    message.attach(MIMEText(body, 'plain'))

    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, message.as_string())
            print(f"✅ Email sent to {recipient_email}")
    except Exception as e:
        print(f"❌ Failed to send email to {recipient_email}: {str(e)}")

# Loop over email IDs
for index, row in df.iterrows():
    recipient = row['Email Address']  # Use the actual column name from your Excel
    send_email(recipient)
