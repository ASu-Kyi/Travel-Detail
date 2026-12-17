import os
from dotenv import load_dotenv
import smtplib

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self):
        load_dotenv()
        self.email = os.getenv("MY_EMAIL")
        self.password = os.getenv("PASSWORD")

    def send_notification(self, notification, users):

        for user in users:
            with smtplib.SMTP("smtp.gmail.com", 587) as connection:
                connection.starttls()
                connection.login(self.email, self.password)
                connection.sendmail(
                    from_addr=self.email,
                    to_addrs=user['whatIsYourEmail?'],
                    msg=f"Subject:Flight Notification\n\n{notification}"
                )
