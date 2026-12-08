#without using global variable
class calculator:
    def __init__(self,x,y):
        self.x = x          #instance attribute
        self.y = y
    def addition(self):
        return self.x + self.y
    def subtraction(self):
        return abs(self.x - self.y)
    def multiplication(self):
        return self.x * self.y
    def division(self):
        if self.y ==0:
            print("division with zero cant be posible")
        else:
            return self.x / self.y
cal = calculator(10,20)
print(cal.x,cal.y)
print(cal.addition())
print(cal.subtraction())
print(cal.multiplication())
print(cal.division())

print()

#using class attribute
class calculator:
    x=40
    y=20
    def __init__(self):
        pass
        
    def addition():
        return calculator.x + calculator.y
    def subtraction():
        return abs(calculator.x - calculator.y)
    def multiplication():
        return calculator.x * calculator.y
    def division():
        if calculator.y ==0:
            print("zero division error")
        else:
            return calculator.x / calculator.y
c = calculator
print(c.addition())
print(c.subtraction())
print(c.multiplication())
print(c.division())

print()

#using global variable
x = 50 
y = 100
class calculator:
    def addition():
        global x
        global y
        return x + y
    def subtraction():
        global x
        global y
        return x - y
    
c1 = calculator
print(c1.addition())
print(c1.subtraction())