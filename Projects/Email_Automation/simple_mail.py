'''
Email Automation using Python --> Set up Gmail app password
(2-Step Verfication on-->We create a project specific Password

We will be using SMTP library (simple Mail Transfer Protocol)
'''

import smtplib
#We need to connect to the server --Gmail
server=smtplib.SMTP("smtp.gmail.com",587)
#print(server)
#start thhe connection
server.starttls()
#now give your login credentials

server.login("ratnaladeepak66@gmail.com","gjex tzsi yorr zlie")
print("Sucess")
#give your desired message
message="This is the First mail sent using Python"
server.sendmail("ratnaladeepak66@gmail.com",
                "thebroo668@gmail.com",message)
server.close()
print("sent mail")











