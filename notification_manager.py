from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self):
        self.client = Client(os.environ['TWILIO_SID'], os.environ["TWILIO_AUTH_TOKEN"])

    def send_whatsapp_message(self, message_body):
        message = self.client.messages.create(
            from_= os.environ["TWILIO_SENDER_NUMBER"],
            to=os.environ["TWILIO_RECEIVER_NUMBER"],
            body=message_body,
        )
        print(message.status, message.sid)
