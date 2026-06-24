# set
music_club = {"issara","siriporn","david","dah"}
color = {"red","green","blie"}
friut = {"orange","banana","watermelon","givi"}

#print(music_club)
#print(f"รายชื่อ {music_club} {color} {friut}")

all_member = music_club | color | friut
#print(f"รายชื่อ {all_member}")

#intersection = หาสมาชิกร่วม (&)
color_fruit = color & friut
print(f"ikp=njv {color_fruit}")

#difference = ส่วนต่างกัน (-)
dif_color_fruit = friut - color
#print(f"รายชื่อ {dif_color_fruit}")

#symmetric difference = อยู่กลุ่มใดกลุ่มหนึ่ง
sym_color_fruit = color ^ friut
print(f"รายชื่อ {sym_color_fruit}")

# การตรวจสอบสมาชิกอยู่ใน set หรือไม่
set_check = {"orange","banana"}
if set_check.issubset(music_club) :
    print("มี")
else :
    print("ไม่มี")
    

   