"""
polymorphism is a -concept of using same method or function or operator to perform 
different tasks depending upon the object or situation 
"""
class Google:
    def employee1(self):
        print("google employee1 krishna")
class Accenture:
    def employee1(self):
        print("accenture employee1 teja")
list_employee =[Google(),Accenture()]
for e in list_employee:
    e.employee1()
# e1 = Google()
# E1 = Accenture()
# e1.employee1()
# E1.employee1()

print()
#METHOD OVER RIDING
"""
SYNTAX For super -> super().function_name ot method_name
"""
class Google:
    def employee1(self):
        
        print("google employee1 krishna")
class Accenture(Google):
    def employee1(self):
        super().employee1()   
        print("accenture employee1 teja")

E1 = Accenture()

E1.employee1()         

"""
1. Method Overriding
Definition: Method overriding occurs when a child class provides its own implementation 
of a method that is already defined in its parent class with the same method name and a compatible parameter list.


2. Method Overloading
Definition: Method overloading is the concept of having multiple methods 
with the same name but different numbers or types of parameters.    

3. Operator Overloading
Definition: Operator overloading is the concept of allowing the same operator 
to perform different operations depending on the type of operands
"""
#Method Over Loading - default arguments or variable length arguments

#pyhon doesnt aloow traditional method over loading
def function1(a,b):
    return a + b
def functione1(a,b,c):
    return a + b + c
def function1(a,b,c,d):
    return a + b + c + d
print(function1(10,20,30,20))

print()

#method overloading
def add1(a,b,c=0,d=0):
    return a + b + c + d
print(add1(1,2))
print(add1(1,2,3))
print(add1(1,2,3,4))


def add2(*a):
    return sum(a)
print(add2(1,2,3,4,6))


#operator overloading
a = 10
b = 20
print(a +b)
lst1 = [10,20]
lst2 = [3,4,5]
print(lst1 + lst2)
str1 ="python"
str2 = " dsa"
print(str1 + str2)



#4 classes, and same method, 4 different objects 