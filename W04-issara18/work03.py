# if - else
a = float(input("กรุณาใส่ค่าเลข:"))

if a >= 1:
    print("ค่าเป็นบวก")
elif a == 0:
    print("ต่าเป็นศูนย์")
else:
    print("ค่าเป็นลบ")
    
#username password
Username = input("Username: ")
password = str(input("password: "))

if Username == "issara" and password == "1234":
    print("เข้าสู่ระบบ สำเร็จ")
else:
    print("Username,password ไม่ถูกต้อง")
