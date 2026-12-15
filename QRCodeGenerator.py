import qrcode
def QRCodeGenerator(data,filename):
  while True:
    
    if(data==""):
      print("Data cannot be empty").strip()
      continue
    if(filename==""):
      print("file name cannot be empty").strip()
  
    else:
     break
 
  qr = qrcode.make(data)

  qr.save(f"{filename}.png")
  print("QR Code generated successfully!")
data = input("Enter text or URL: ")
filename=input("enter file name:")
QRCodeGenerator(data,filename)