class Employee:
    def __init__(self,id,salary):
        self.id=id
        self.salary=salary
    
    def get_info(self):
       return f"EmployeeID {self.id} Salary {self.salary}"

class SalesEmployee(Employee):
    def __init__(self,id,salary,sales=0):
        super().__init__(id,salary)
        self.sales=sales   
        
    def get_info(self):
        return f"EmployeeID {self.id} Salary {self.salary} Sales: {self.sales}"
    
   
id=int(input("Enter the id : "))
salary=int(input("Enter the salary : "))
sales =int(input("Enter the sales"))

e=Employee(id,salary)
print(e.get_info())
e=SalesEmployee(id,salary,sales)
print(e.get_info())