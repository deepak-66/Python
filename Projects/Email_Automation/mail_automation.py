'''
Now will be using Python emila package library to add subjacts and to address in the mail...
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
#give from from address ,to address,subject
From="ratnaladeepak66@gmail.com"
To="thebroo668@gmail.com"
Subject="Python Fullstack with AI Classes"
msg=MIMEMultipart()
print(msg)
msg['From']=From
msg['To']=To
msg['Subject']=Subject
body='Hope this will successfully sent'
msg.attach(MIMEText(body))
#entire message to string format
text=msg.as_string()
#same as previouse SMTP usage
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,"gjex tzsi yorr zlie")
server.sendmail(From,To,text)
print("Mail sent successfully")
server.quit()

