##1.Define a class Student with attributes name, roll_number, and marks.
##Implement a method display_info() that prints the details of the student.
##Create an instance of Student and call the display_info() method to display
##the student's details.

class student:
    def __init__(self,name,roll_number,marks):
        self.name=name
        self.roll=roll_number
        self.marks=marks

    def display_info(self):
        print("----Student Details----")
        print(f"Student name={self.name}")
        print(f"student roll_number={self.roll}")
        print(f"marks obtained={self.marks}")

s1=student("sangam",74,(67,87,75,83))
s1.display_info()
