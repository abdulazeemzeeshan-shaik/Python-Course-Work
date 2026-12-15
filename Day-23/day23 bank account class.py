"""

Create a Python program using Inheritance with the following requirements:
1. Create a parent class named BankAccount.
2. Inside the parent class, define the following bank account details:
   - Account holder name
   - Account number
   - Bank name
   - Branch name
   - Account balance
3. Create a child class named ATM that inherits from the BankAccount class.
4. Inside the child class, create a constructor (__init__) to initialize the ATM PIN.
5. Display all the bank account details along with the ATM PIN using appropriate methods.
6. Create an object of the child class and access both parent-class and child-class properties.
Expected concepts:
- Class and Object
- Single Inheritance
- __init__() constructor
- self keyword
- Parent and Child class
- super() function

"""

class bank_account:
    def __init__(self,acct_holder_name,acct_no,bank_name,branch_name,acct_balance):
        self.acct_holder_name = acct_holder_name
        self.acct_no = acct_no
        self.bank_name = bank_name
        self.branch_name = branch_name
        self.acct_balance = acct_balance
        pass
class bank_account:
    acct_holder_name ="Shaik Abdul Azeem Zeeshan"
    acct_no=9898
    bank_name="kotak"
    branch_name="kukatpally"
    acct_balance = 5500
    def acct_details(self):
        print("Account Holder:",self.acct_holder_name)
        print("acct_no:",self.acct_no)
        print("bank name:",self.bank_name)
        print("branch name:",self.branch_name)
        print("account balance:",self.acct_balance)

class ATM(bank_account):
    def __init__(self,atm_pin):
        self.atm_pin = atm_pin
    def pin(self):
        print("ATM pin :",self.atm_pin)

d1 =ATM(9704)
d1.acct_details()
d1.pin()