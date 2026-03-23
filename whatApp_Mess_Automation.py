# 1 -> Install required Libraries
from twilio.rest import Client
from datetime import datetime,timedelta
import time

# 2 -> twilio credentails
account_std = 'YOUR-ACCOUNT_SID' # which is generated from your Twilio when you login
auth_token = 'YOUR-AUTH-TOKEN'

clint = Client(account_std, auth_token)

# 3 -> degine send message function
def send_Whatsapp_message(recipient_number,message_body):
    try:
        message = clint.messages.create(
            from_ = 'whatsapp:+1234567',#which is given by Twilio
            body=message_body,
            to=f'whatsapp:{recipient_number}'
        )
        print(f'Message sent successfully! Message SID{message.sid}')
    except Exception as e:
        print("Error: ",e)

# 4 -> user input
name = input("Enter the recipient name = ")
recipient_number = input("Enter the recipient Whatsapp number with country code (e.g, +123456) = ")
message_body = input(f"Enter the message you wnat to send {name} = ")

# 5 -> parse date/time and calculate delay
date_str = input("Enter the date to send the message (YYYY-MM-DD) = ")
time_str = input("Enter the time to send the message (HH:MM in 24hour format) = ")

# datetime
schedule_datetime = datetime.strptime(f'{date_str} {time_str}',"%Y-%m-%d %H:%M")
current_datetime = datetime.now()

time_difference = schedule_datetime - current_datetime
delay_second = time_difference.total_seconds()

if delay_second <= 0:
    print("The specified time is in the past. Please enter a future data and time: ")
else:
    print(f"Message scheduled to be sent to {name} at {schedule_datetime}.")

    # Wait until the scheduled time
    time.sleep(delay_second)

    # send the message
    send_Whatsapp_message(recipient_number,message_body)