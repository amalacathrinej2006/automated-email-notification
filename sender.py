import csv
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

print("EMAIL:", EMAIL)
print("PASSWORD:", PASSWORD)

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

smtp_server = "smtp.gmail.com"
port = 587

server = smtplib.SMTP(smtp_server, port)
server.starttls()
server.login(EMAIL, PASSWORD)

log = open("sent_log.txt", "w", encoding="utf-8")

with open("customers.csv", "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        name = row["Name"]
        receiver = row["Email"]

        message = MIMEMultipart()

        message["From"] = EMAIL
        message["To"] = receiver
        message["Subject"] = "Tour Booking Confirmation"

        body = f"""
Hello {name},

Thank you for contacting us.

Your enquiry has been received successfully.

Our team will contact you shortly.

Regards,
Growfinix Travel Team
"""

        message.attach(MIMEText(body, "plain"))

        try:
            server.sendmail(
                EMAIL,
                receiver,
                message.as_string()
            )

            print(f"Email sent to {name}")

            log.write(f"SUCCESS : {receiver}\n")

        except Exception as e:

            print(f"Failed : {receiver}")

            log.write(f"FAILED : {receiver}\n")
            log.write(str(e) + "\n")

log.close()

server.quit()

print("\nAll emails processed.")