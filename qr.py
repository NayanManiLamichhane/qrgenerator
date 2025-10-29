import qrcode
url=input("ENTER URL THAT YOU WANT TO GENERATE QR CODE OF: ")
img=qrcode.make(url)


# save the qrcode to iage file
img.save('qrgenerator.png')

#display the qrcode
img.show()
