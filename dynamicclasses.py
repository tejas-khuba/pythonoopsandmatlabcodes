#role of dynamic jumping of object while object creation (in __init__ method)
#i.e. while object creation, even though s1 is on the left hand side of "=", it will perform dynamic jumping in the
#__init__ constructor method (like in the "." case)
class Student:
    name="navin"
    rollno="8206"
    def __init__(selg,name,rollno):
        selg.name=name
        selg.rollno=rollno
        print("object created successfully")
    
    def show(selg):
        return selg.name+" "+selg.rollno
    
s1=Student("tejas","8205")
print(s1.show())
print("this is just a statement for print")
