#วันนี้ทำไร
phone_book ={}
phone_book2 = dict()

#สร้างค่าใน Dict
student = {
    "name": "issara",
    "age": 22,
    "gender": "male",
    "tel": "095-742-8445"
}
#ลบค่า
del student["age"]
remove_value = student.pop("age","none")
print(student)

#######################
#แก้ไขค่า
# print(student["gender"])
#student["age"] = "23"
#student["gender"] = "male"
#print(student["age"])
#print(student.["gender"])
#print(student["name"])
#name_student = student.get("age","ไม่พบข้อมูล")
#print(name_student)

#ROOM_NUMBER, CAPACITY, EQUIPMENT, TEACHER,
class_room = {
    "ROOM_NUMBER": "R302",
    "CAPACITY": 30,
    "EQUIPMENT": ["Computer", "Projector", "microphone"],
    "TEACHER":{
        "name": "Ms. Somchai",
        "subject": "programming",
        "tel": "080-800-0888"
    }  
}
class_room_check = class_room.get("TEACHER").get("tel")
