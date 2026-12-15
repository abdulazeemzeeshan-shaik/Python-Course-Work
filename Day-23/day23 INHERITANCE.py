#5 Types of Inheritance
"""
1.single level --- A(parent)-> B(child)
2.multiple level--- A,B -> C
3.multi-level --- A -> B -> C
4.hierarchial --- A -> B, A -> C
5.Hybrid ---combines two or more different types of inheritance in a single program.
"""
#1. Single Inheritance

class company:
    company_name = "codegnan"
    def rules(self):
        print("work under the company")
class employee(company):
    def work(self):
        print("employee work")
employee1 = employee()
employee1.work()
employee1.rules()
print(employee1.company_name)

print()

#2.multiple inheritance
class employee1:
    def frontend(self):
        print("frontend developer")
class employee2:
    def backend(self):
        print("backend developer")
class employee3(employee1,employee2):
    def full_stack(self):
        print("full stack developer")
emp = employee3()
emp.frontend()
emp.backend()
emp.full_stack()

print()

#3.multi-level inheritance
class CEO:
    def idea(self):
        print("generates idea")
class HR(CEO):
    def hiring(self):
        print("Hires employees")
class employee(HR):
    def work(self):
        print("COOLIE ")
c= employee()
c.idea()
c.hiring()
c.work()

print()

#4.Hierarchial Inheritance
class classroom:
    def class_room(self):
        print("room 1")
class students(classroom):
    def student_strength(self):
        print("40 students")
class subject(classroom):
    def python(self):
        print("python subject")
class subject_2(classroom):
    def aptitude(self):
        print("aptitude subject")

std = students()
sub1 = subject()
sub2 = subject_2()
std.class_room()
std.student_strength()
sub1.class_room()
sub1.python()
sub2.class_room()
sub2.aptitude()

print()

#5.Hybrid Inheritance        
class student:
    def reading(self):
        print("reading")
class working(student):
    def work(self):
        print("working as an intern")       #combination of  hierarchial & multiple inheritance
class profession(student):
    def employee_coolie(self):
        print("employee or Coolie")

class working_profession(working,profession):
    def full_time(self):
        print("full time ")
std = working_profession()
std.work()
std.employee_coolie()
std.full_time()


print()
#combination of  single  & multiple inheritance
class student:
    def reading(self):
        print("reading")
                                                    
class profession:
    def employee_coolie(self):
        print("employee or Coolie")

class working_profession(student,profession):
    def full_time(self):
        print("full time ")

class internship(working_profession):
    def intern(self):
        print("working as intern")
cool = internship()
cool.reading()
cool.employee_coolie()
cool.full_time
cool.intern()

print()

#single inheritance using constructor
class company:
    def __init__(self,company_name,company_localtion):
        self.company_name = company_name
        self.company_location = company_localtion
    def rules(self):
        print("works under the company")
class employee(company):
    def work(self):
        print("employee work")
emp = employee("codegnan","hyderabad")
emp.rules()
emp.work()


print()



class zeeshan:
    def name(self):
        print("zee")
class azeem(zeeshan):
    def help(self):
        print("helping nature")
class abdul(zeeshan):
    def introvert(self):
        print('introvert')
class shaik(abdul,azeem):
    def good(self):
        print("good ")
z = shaik()

z.name()
z.help()
