# class Student:

#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def average(self):
#         sum=0
#         for i in self.marks:
#             sum+=i
#         print(self.name,sum/3)

# s1=Student("nish",[99,90,87])
# s1.average()
# s1.name="nishika"
# s1.average()

# class Account:
#     def __init__(self,bal,acc):
#         self.balance=bal
#         self.account_no=acc
#     def debit(self,amount):
#         self.balance-=amount
#         print("debit=",amount)
#         print(self.final())
#     def credit(self,amount):
#             self.balance+=amount
#             print("credit= ",amount)
#             print(self.final())
#     def final(self):
#         return self.balance


# acc1=Account(10000,12345)
# print(acc1.balance)
# print(acc1.account_no)
# acc1.debit(5000)
# acc1.credit(10000)
# acc1.credit(400)
# acc1.debit(500)


# q1
# class Student:
#     def __init__(self,name,age ,course):
#         self.name=name
#         self.name=name
#         self.age=age
#         self.course=course

# s1=Student("Priya",18,"b.com")
# print(s1.name,s1.age,s1.course)
# s2=Student("Riya",18,"b.com")
# print(s2.name,s2.age,s2.course)

# class BankAccount:
#     def __init__(self,account_holder,balance):
#         self.account_holder=account_holder
#         self.balance=balance
#     def deposit(self,amount):
#         self.balance+=amount
#         print("deposit=",amount)
#         print(self.final())
#     def withdraw(self,amount):
#             self.balance-=amount
#             print("withdraw=",amount)
#             print(self.final())
#     def final(self):
#         return self.balance

# acc1=BankAccount("nishika",10000)
# print(acc1.account_holder,acc1.balance)
# acc1.deposit(5000)
# acc1.withdraw(1000)
# print("Final amount=",acc1.balance)

# class circle:
#     def __init__(self,radius):
#         self.radius=radius 
#     def area(self):
#         return 22/7*self.radius**2
#     def primeter(self):
#         return 2*22/7*self.radius
# c1=circle(21)
# print(c1.area())
# print(c1.primeter())

# class Employee:
#     def __init__(self,role,dept,salary):
#         self.role=role
#         self.dept=dept
#         self.salary=salary
#     def showDetails(self):
#         print("role= ",self.role)
#         print("dept= ",self.dept)
#         print("salary= ",self.salary)
# class Engineer(Employee):
#     def __init__(self, name,age):
#         self.name=name
#         self.age=age
#         super().__init__("engineer", "IT", 15000)
    
# e1=Engineer("Kavya","22")
# e1.showDetails()

# class order:
#     def __init__(self,item,price):
#         self.item=item
#         self.price=price
#     def __gt__(self,o2):
#         return self.price>o2.price      
# o1=order("chips",10)
# o2=order("coffee",5)
# print(o1>o2)