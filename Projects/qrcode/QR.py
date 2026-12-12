#building a QRcode scanner using Python

import pyqrcode
import png

qr_link=https://www.linkedin.com/in/ratnala-deepak-09bb66341/
qr=pyqrcode.create(qr_link)
print(qr)
qr.png("myqr.png",scale=15)











