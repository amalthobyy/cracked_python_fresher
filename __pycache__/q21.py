class Home:
    def __init__(self):
          pass
   
    def room1(self):
        width = 100
        breadth = 100
        print(f"Area of the room1={width*breadth},width={width},breadth={breadth}")


    def room2(self):
      width = 100
      breadth = 100
      print(f"Area of the room2={width*breadth},width={width},breadth={breadth}")


    def dinninghall(self):
      width = 100
      breadth = 100
      print(f"Area of the dinninghall={width*breadth},width={width},breadth={breadth}")


    def bathroom(self):
      width = 100
      breadth = 100
      print(f"Area of the bathroom={width*breadth},width={width},breadth={breadth}")


    def kitchen(self):
        width = 200
        breadth = 250
        print(f"Area of the kitchen={width*breadth},width={width},breadth={breadth}")


class FirstHome(Home):
    def study_room(self):
        width = 150
        breadth = 200
        print(f"Area of the studyroom={width*breadth},width={width},breadth={breadth}")
         
class SecondHome(Home):
    def work_Area(self):
        width = 150
        breadth = 150
        print(f"Area of the work area={width*breadth},width={width},breadth={breadth}")




first_home = FirstHome()
first_home.room1()
first_home.room2()
first_home.dinninghall()
first_home.bathroom()
first_home.kitchen()
first_home.study_room()
print()
second_home = SecondHome()
second_home.room1()
second_home.room2()
second_home.dinninghall()
second_home.bathroom()
second_home.kitchen()
second_home.work_Area()
