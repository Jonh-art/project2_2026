import RPi.GPIO as GPIO
import time
import smtplib
from email.message import EmailMessage

SENSOR_PIN = 4

FROM_EMAIL = "2486419575@qq.com"
EMAIL_PASSWORD = "bbbzotwajodedjda"
TO_EMAIL = "2486419575@qq.com"

EMAIL_COOLDOWN = 30

last_email_time = 0

def send_water_alert():
    global last_email_time
    current_time = time.time()
    if current_time - last_email_time < EMAIL_COOLDOWN:
        return
    try:
        msg = EmailMessage()
        msg.set_content("WARNING: Soil is too dry! Please water your plant immediately!")
        msg['From'] = FROM_EMAIL
        msg['To'] = TO_EMAIL
        msg['Subject'] = "【Raspberry Pi Alert】Plant Needs Watering"

        server = smtplib.SMTP('smtp.qq.com', 587, timeout=15)
        server.starttls()
        server.login(FROM_EMAIL, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()

        print(" Alert email sent successfully!")
        last_email_time = current_time

    except Exception as e:
        print(" Failed to send email:", e)

GPIO.setmode(GPIO.BCM)
GPIO.setup(SENSOR_PIN, GPIO.IN)

print("    Plant Soil Moisture Monitor System Started —— Running")
print("=" * 55)

try:
    while True:
        soil_state = GPIO.input(SENSOR_PIN)

        if soil_state == 1:
            print("Soil is DRY —— Needs Watering")
            send_water_alert()
        else:
            print("Soil is WET —— Status Normal")

        time.sleep(2)

except KeyboardInterrupt:
    print(" Program stopped safely")

finally:
    GPIO.cleanup()
