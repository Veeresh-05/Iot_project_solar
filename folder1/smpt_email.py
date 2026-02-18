# Complete Project Details: https://RandomNerdTutorials.com/raspberry-pi-send-email-python-smtp-server/

import smtplib
from email.message import EmailMessage

#Set the sender email and password and recipient emai�
from_email_addr ="sidiot69@gmail.com"
from_email_pass ="ajdt qygx wblf bojz"
to_email_addr ="usrnm13570@gmail.com"

# Create a message object
msg = EmailMessage()

# Set the email body
body ="""Dear Esteemed Winner,\n\nI, Prince Abdul Karim Al-Farsi of the Royal House of Morocco, extend my warm greetings.
It brings me great honour to inform you that your email ID was randomly selected in our Royal International Goodwill Program.!\n"""
msg.set_content(body)

# Set sender and recipient
msg['From'] = from_email_addr
msg['To'] = to_email_addr

# Set your email subject
msg['Subject'] = 'URGENT: Royal Reward Notification for Mr. Monish L'

# Connecting to server and sending email
# Edit the following line with your provider's SMTP server details
server = smtplib.SMTP('smtp.gmail.com', 587)

# Comment out the next line if your email provider doesn't use TLS
server.starttls()
# Login to the SMTP server
server.login(from_email_addr, from_email_pass)

# Send the message
server.send_message(msg)

print('Email sent')

#Disconnect from the Server
server.quit()