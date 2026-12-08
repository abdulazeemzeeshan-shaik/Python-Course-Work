# class PFS71:
#     python_trainee = "ZEESHAN" #class attribute
#     def attend_class(self):
#         print("attend the class")
#     def exam(self):
#         print("writing the exam")
#     def mock_interviews(self):
#         print("attending mock interviews")

# student1 = PFS71()
# print(student1.python_trainee)
# student1.mock_interviews()

# # class employee():
# #     employee_name = "zeeshan"
# #     def employee_salary(self):
# #         print("4lpa")
# #     def employee_shift(self):
# #         print("9-6")

# # employee_details =employee()
# # print(employee_details.employee_name)
# # employee_details.employee_salary()



# # CONSTRUCTOR
# class company:
#     company_name = "ACCENTURE"
#     company_location = "Hyderabad"
#     @classmethod
#     def placements(instance):        #without classmethod it gives error because instance is not defined
#         print(instance.company_name)
#     @staticmethod
#     def drive():
#         print("conducting drive")
# #constructor
# #Instances
#     def __init__(self,e_id,e_name,e_salary): 
#         self.e_id = e_id # or self.anything =e_id
#         self.e_name = e_name
#         self.e_salary = e_salary
#         print(f"employee id is {e_id},employee name is {e_name},employee salary is {e_salary}")
    
    
#     def e_shift(self):
#         print("9-6")
#     def e_working(self):
#         print("hybrid")
# employee1 = company(155,"azeem",100000)
# employee2 = company(156,"abdul",150000)
# print(employee1.company_name)
# employee2.e_shift()
# print(employee1.e_working())
# employee1.e_working()
# employee1.placements()
# print()

#create  ATM details
#balance = 100000
class ATM:
    acct_holder ="ZEEESHAN"
    acct_no = 12345
    bank = "SBI"
    balance = 100000  # balance is inside the class if it is outside the class we need to use global variable
    @classmethod
    def bank_name(self):
        print(self.bank)
    @staticmethod
    def bank_location():
        print("bank location:kphb")
    def __init__(self,pin,card_no):
        
        self.card_no = card_no
        self.pin =pin
        
    def withdraw(self,amount):
        #global balance
        self.amount = amount
        if self.amount < ATM.balance :
            ATM.balance -= self.amount
            print(f"{self.amount} withdrawn,current balance is {ATM.balance}")
            
        else:

            print("insufficient balance")
    def deposit(self,amount):
        #global balance
        self.amount = amount
        if self.amount < 0:
            print("amount cant be negative")
        else:
           ATM.balance += self.amount
           print(f"{self.amount} and balance is {ATM.balance}")



print(ATM.acct_holder)
ATM.bank_name()
ATM.bank_location()
customer1 = ATM(1234,852)
customer2 = ATM(5678,155)
customer1.withdraw(5000)
customer1.deposit(4000)




