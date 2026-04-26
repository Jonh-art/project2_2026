import smtplib
from email.message import EmailMessage

from_email_addr = "2486419575@qq.com"
from_email_pass = "bbbzotwajodedjda"
to_email_addr = "2486419575@qq.com"

msg = EmailMessage()
msg.set_content("Raspberry Pi: Plant Moisture Alert Test")
msg['From'] = from_email_addr
msg['To'] = to_email_addr
msg['Subject'] = "TEST EMAIL FROM PI"

try:
    server = smtplib.SMTP('smtp.qq.com', 587, timeout=10)
    server.ehlo()
    server.starttls()
    server.ehlo()
    server.login(from_email_addr, from_email_pass)
    server.send_message(msg)
    server.quit()
    print("Email Sent Successfully!")
except Exception as e:
    print("Email Send Failed:", type(e).__name__, str(e))

