import smtplib  as s
ob = s.SMTP('smtp.gmail.com', 587)
ob.ehlo()
ob.starttls()
ob.login("your gmail" , "your  password")
subject = input("Enter the subject of mail: ")
body = input("Enter the body of mail: ")
msg = f"Subject: {subject}\n\n{body}"
listadd = ["reciever email id","reciever email id","reciever email id..."]
ob.sendmail("your gmail", listadd, msg)
print("Mail Sent")
ob.quit()
