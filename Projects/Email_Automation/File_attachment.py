'''
Now will be using Python emila package library to add subject,
to address,along with file attachment in the mail...
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

#give from from address ,to address,subject

From="ratnaladeepak66@gmail.com"
To="balakrishnauddandam@gmail.com"
Subject="This mail was sent through e-mail automation"
app_password='gjex tzsi yorr zlie'
body='''Hii... This mail was sent by using emial autimation if u got the mail don't tyr to give replay to this
the user note able to give replay to u sir
Thank You Sir!!!'''

msg=MIMEMultipart()
#msg['From']=From
msg['To']=To
msg['Subject']=Subject
#now we nee to attacha file
attach="C:\PFS7\Projects\Email_Automation\WIN_20261128_17_37_45_Pro.jpg"
msg.attach(MIMEText(body))
#now we need to get the file headers
part=MIMEBase('application','octet-stream')
part.set_payload(open(attach,'rb').read())
#once we set payloade we need encode the data...
encoders.encode_base64(part)
part.add_header("Content-Disposition",
                'attachment;filename="%s"'
                %(os.path.basename(attach)))
msg.attach(part)
#finally convert to string
text=msg.as_string(part)

#same as previouse SMTP usage
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,"gjex tzsi yorr zlie")
server.sendmail(From,To,text)
print("Mail sent successfully")
server.quit()

