
import imaplib
import smtplib
import email
from email.mime.text import MIMEText
import time
import re

from router import route_email

# 🔐 Your credentials (use app password)
EMAIL = "varshaanbumani23@gmail.com"
APP_PASSWORD = "yzis nqoz qzjc zqcp"


# 📧 Extract clean email
def extract_email(sender):
    match = re.search(r'<(.+?)>', sender)
    return match.group(1) if match else sender


# 📩 READ EMAILS (ONLY UNSEEN)
def read_emails():
    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(EMAIL, APP_PASSWORD)

    mail.select("inbox")

    status, messages = mail.search(None, '(UNSEEN)')
    email_ids = messages[0].split()

    emails = []

    for e_id in email_ids:
        status, msg_data = mail.fetch(e_id, "(RFC822)")

        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])

                sender = msg["From"]
                subject = msg["Subject"]

                body = ""

                if msg.is_multipart():
                    for part in msg.walk():
                        if part.get_content_type() == "text/plain":
                            body = part.get_payload(decode=True).decode(errors="ignore")
                            break
                else:
                    body = msg.get_payload(decode=True).decode(errors="ignore")

                emails.append((e_id, sender, subject, body))

    return mail, emails


# 📤 SEND REPLY
def send_reply(to_email, subject, body):
    msg = MIMEText(body)
    msg["Subject"] = "Re: " + subject
    msg["From"] = EMAIL
    msg["To"] = to_email

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login(EMAIL, APP_PASSWORD)
    server.send_message(msg)
    server.quit()


# 🤖 MAIN BOT LOGIC
def run_email_bot():
    mail, emails = read_emails()

    if not emails:
        print("No new emails.")

    for e_id, sender, subject, body in emails:
        print("\nProcessing:", subject)

        user_email = extract_email(sender)

        try:
            category, response = route_email(user_email, body)

            print("Detected:", category)
            print("Sending reply to:", user_email)

            send_reply(user_email, subject, response)

            # ✅ mark as read
            mail.store(e_id, '+FLAGS', '\\Seen')

            print("Replied successfully!")

        except Exception as e:
            print("Error processing email:", e)

    mail.logout()


# 🔁 RUN CONTINUOUSLY
if __name__ == "__main__":
    while True:
        print("\nChecking for new emails...")
        run_email_bot()
        time.sleep(30)