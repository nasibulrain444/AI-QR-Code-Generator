import qrcode
img= qrcode.make(input("Enter the data:"))
type(img)
img.save(input("Enter the file name:")+".png")
