written = int(input("enter mark of written exam"))
lab = int(input("enter the mark of lab exam"))
Assign = int(input("enter the mark of Assignments"))
grade = (written*70)/100 + (lab*20)/100 + (Assign*10)/100

print("your overallGrade is:",grade)

