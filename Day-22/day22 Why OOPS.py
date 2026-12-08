"""
WHY OOPS?
1. reuse
2.reduce the complexity
3.reduce the code duplication

"""
#1.ENCAPSULATION
class employee:
    def __init__(self,name,ID,project,salary):
        self.name = name
        self.ID= ID
        self._project = project
        self.__salary = salary

    def emp_details(self):
        print(f" {self.name},{self.ID},{self._project}")
    def emp_salary(self):
        return self.__salary

emp = employee("Zeeshan",1234,"python",10000)

emp.emp_details()
emp.emp_salary()
print(emp.name)
print(emp.name)
print(emp.ID)
print(emp._project)
#print(emp.__salary) gives error because salary is private
print(emp.emp_salary())
