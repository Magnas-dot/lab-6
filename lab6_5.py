##5. Define a class Person with attributes name and age. Derive a class Employee
##from Person with additional attributes employee_id and salary. Implement a
##method display_employee() in Employee that prints all the details. Create an
##instance of Employee and display the information.

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age



class Employee(Person):
    def __init__(self,name,age,employee_id,salary):
        super().__init__(name,age)
        self.id=employee_id
        self.salary=salary

    def display_employee(self):
        print(f"Employee Name:{self.name}")
        print(f"Employee Age:{self.age}")
        print(f"Employee ID:{self.id}")
        print(f"Employee Salary:{self.salary}")

        
employee1=Employee("sugam",20,"081BEL074",50000)
employee1.display_employee()







        
