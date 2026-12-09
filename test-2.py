# q1
# units = int(input("enter units: "))
# if units<=100:
#     bill = units *2
# elif units<=200:
#     bill =(100 *2) + ((units-100) *3)
# else:
#     bill = (100 *2) + (100*3) + ((units-200) *5)
# print("electricity bill = ₹",bill)

# q2
# m1 = int(input("Enter marks of subject 1: "))
# m2 = int(input("Enter marks of subject 2: "))
# m3 = int(input("Enter marks of subject 3: "))
# m4 = int(input("Enter marks of subject 4: "))
# m5 = int(input("Enter marks of subject 5: "))
# total = m1 + m2 + m3 + m4 + m5
# percentage = total / 5
# print("total:", total)
# print("percentage:", percentage)
# if m1 < 35 or m2 < 35 or m3 < 35 or m4 < 35 or m5 < 35:
#     print("fail")
# else:
#     print("pass")
#     if percentage >= 75:
#         print("grade: A")
#     elif percentage >= 60:
#         print("grade: B")
#     elif percentage >= 50:
#         print("grade: C")
#     elif percentage >= 35:
#         print("grade: D")

# q3
# balance=10000
# while True:
#     print("1.Check Balance")
#     print("2.Deposit")
#     print("3.Withdraw")
#     print("4.Exit")
#     break
# choice=int(input("enter your choice; "))
# if choice==1:
#     print("final balance:", balance)
# elif choice==2:
#     amount=int(input("enter the amount: "))
#     balance=balance+amount
#     print("deposit sucessfull")
#     print("balance: ",balance)
# elif choice==3:
#     amount=int(input("enter the amount: "))
#     balance=balance-amount
#     print("withdraw sucessfull")
#     print("balance: ",balance)
# elif choice==4:
#     print("thank you !!")
#     print("exit")

# q4
# password=input("enter a password: ")
# number=False
# uppercase=False
# lowercase=False
# for ch in password:
#     if ch.isdigit():
#         number=True
#     elif ch.upper():
#         uppercase=True
#     elif ch.lower():
#         lowercase=True 
# if password==len(password)>=8 and number and uppercase and lowercase:
#     print("strong password")
# else:
#     print("weak password")

# q5
# product=input("enter the product: ")
# price=int(input("enter the price: "))
# total=0          
# total+=price
# if total>50000:
#     discount=total*10/100
# elif total>20000:
#     discount=total*5/100
# else:
#     print(total)
# total=price-discount
# print(total)

# # q6
# def ticket_booking():
#     movie = input("Enter movie name: ")
#     tickets = int(input("Enter number of tickets: "))
#     ticket_type = input("Enter ticket type: ")
#     if ticket_type == "regular":
#         price = 150
#     elif ticket_type == "premium":
#         price = 250
#     elif ticket_type == "VIP":
#         price = 400
#     else:
#         print("invalid ticket type")
#         return
#     total = tickets * price
#     if tickets > 5:
#         discount = total * 0.10
#     else:
#         discount = 0
#     final = total - discount
#     print("movie =", movie)
#     print("total =", total)
#     print("discount =", discount)
#     print("final amount =", final)

# ticket_booking()

# q7
# def salary_calculator(name, basic):
#     hra = basic*0.20
#     da = basic*0.10
#     gross = basic+hra+da
#     tax = gross*0.05
#     net = gross-tax
#     print("Employee =", name)
#     print("Gross Salary =", gross)
#     print("Tax =", tax)
#     print("Net Salary =", net)
# name = input("Enter employee name: ")
# basic = float(input("Enter basic salary: "))
# salary_calculator(name, basic)

# q8
# contacts = {}
# while True:
#     print("1. Add Contact")
#     print("2. Search Contact")
#     print("3. Delete Contact")
#     print("4. Display All")
#     print("5. Exit")
#     choice = int(input("Enter choice: "))
#     if choice == 1:
#         name = input("Enter name: ")
#         number = input("Enter number: ")
#         contacts[name] = number
#         print("Contact added")
#     elif choice == 2:
#         name = input("Enter name: ")
#         if name in contacts:
#             print("Number =", contacts[name])
#         else:
#             print("Contact not found")
#     elif choice == 3:
#         name = input("Enter name: ")
#         if name in contacts:
#             del contacts[name]
#             print("Contact deleted")
#         else:
#             print("Contact not found")
#     elif choice == 4:
#         for name, number in contacts.items():
#             print(name, ":", number)
#     elif choice == 5:
#         break
#     else:
#         print("Invalid choice")

# q9
# text = input("enter paragraph: ")
# words = text.lower().split()
# print("words =", len(words))
# print("characters =", len(text))
# print("vowels =", sum(1 for ch in text.lower() if ch in "aeiou"))
# print("consonants =", sum(1 for ch in text.lower() if ch.isalpha() and ch not in "aeiou"))
# print("spaces =", text.count(" "))
# frequency = {}
# for word in words:
#     frequency[word] = frequency.get(word, 0) + 1
# duplicates = []
# for word, count in frequency.items():
#     if count > 1:
#         duplicates.append(word)
# print("duplicate words =", duplicates)
# if frequency:
#     most_frequent = max(frequency, key=frequency.get)
#     print("most frequent word =", most_frequent)

# q10
# expenses = {}
# n = int(input("Enter number of expenses: "))
# for i in range(n):
#     category = input("enter category: ")
#     amount = float(input("enter amount: "))
#     if category in expenses:
#         expenses[category] += amount
#     else:
#         expenses[category] = amount
# total = 0
# for category, amount in expenses.items():
#     print(category, "=", amount)
#     total += amount
# highest = max(expenses)
# print("total expense =", total)
# print("highest expense category =", highest)

# q11
# menu = {
#     "Pizza": 120,
#     "Burger": 80,
#     "Sandwich": 60,
#     "Coffee": 40
# }
# bill = {}
# while True:
#     print("Menu")
#     print("Pizza - 120")
#     print("Burger - 80")
#     print("Sandwich - 60")
#     print("Coffee - 40")
#     print("0. Finish")
#     item = input("enter youur order: ")
#     if item == "0":
#         break
#     if item in menu:
#         quantity = int(input("Enter quantity: "))
#         if item in bill:
#             bill[item]+=quantity
#         else:
#             bill[item]=quantity
#     else:
#         print("Item not there")
# subtotal = 0
# print("Bill")
# for item, quantity in bill.items():
#     amount = menu[item] * quantity
#     print(item, quantity, amount)
#     subtotal += amount
# gst = subtotal * 0.05
# total = subtotal + gst
# print("Subtotal =", subtotal)
# print("GST =", gst)
# print("Total =", total)

# q12
# seats = [10]
# while True:
#     print("1. Book Seat")
#     print("2. Cancel Seat")
#     print("3. Show Available Seats")
#     print("4. Show Booked Seats")
#     print("5. Exit")
#     choice = int(input("Enter choice: "))
#     if choice == 1:
#         seat = int(input("Enter seat number (1-10): "))
#         if seats[seat - 1] == 0:
#             seats[seat - 1] = 1
#             print("Seat booked")
#         else:
#             print("Seat already booked")
#     elif choice == 2:
#         seat = int(input("Enter seat number: "))
#         if seats[seat - 1] == 1:
#             seats[seat - 1] = 0
#             print("Seat cancelled")
#         else:
#             print("Seat is not booked")
#     elif choice == 3:
#         for i in range(10):
#             if seats[i] == 0:
#                 print(i + 1, end=" ")
#     elif choice == 4:
#         for i in range(10):
#             if seats[i] == 1:
#                 print(i + 1, end=" ")
#     elif choice == 5:
#         break
#     else:
#         print("Invalid choice")



# q13
# student={}
# s=int(input("enter number of student: "))
# for i in range(s):
#     name = input("Enter student name: ")
#     total = int(input("Enter total classes: "))
#     present = int(input("Enter present classes: "))
#     student[name] = [total, present]
# present_count = 0
# absent_count = 0
# for name, data in student.items():
#     total = data[0]
#     present = data[1]
#     absent = total - present
#     percentage = (present / total) * 100
#     present_count += present
#     absent_count += absent
#     print(name, "Attendance =", percentage, "%")
#     if percentage < 75:
#         print(name, "is below 75%")
# print("Present Count =", present_count)
# print("Absent Count =", absent_count)

# q14
# def digit_sum(n):
#     if n==0:
#         return 0
#     return n%10+digit_sum(n//10)
# num=int(input("enter the numbers: "))
# print("Digit sum: ",digit_sum(num))

# q15
# def digit_count(n):
#     if n==0:
#         return 0
#     return 1+digit_count(n//10)
# num=int(input("enter the numbers: "))
# print("Digit count: ",digit_count(num))

# q16
# def coin_amount(amount, coins):
#     if amount == 0:
#         return True
#     if amount < 0:
#         return False
#     for coin in coins:
#         if coin_amount(amount - coin, coins):
#             return True
#     return False
# coins = [1, 2, 5]
# amount = int(input("Enter amount: "))
# if coin_amount(amount, coins):
#     print("Amount can be formed")
# else:
#     print("Amount cannot be formed")

# q17
# class FoodItem:
#     def __init__(self, name, price, quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
#     def calculate_total(self):
#         return self.price * self.quantity
#     def display_item(self):
#         print(self.name, self.price, self.quantity)
# food1 = FoodItem("Pizza", 200, 2)
# food2 = FoodItem("Burger", 100, 3)
# food3 = FoodItem("Coffee", 50, 2)
# food1.display_item()
# food2.display_item()
# food3.display_item()
# total = food1.calculate_total() + food2.calculate_total() + food3.calculate_total()
# print("Total Bill =", total)

# # q18
# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
#         self.is_available = True
#     def borrow_book(self):
#         if self.is_available:
#             self.is_available = False
#             print("Book borrowed")
#         else:
#             print("Book is not available")
#     def return_book(self):
#         self.is_available = True
#         print("Book returned")
#     def display_details(self):
#         print("Title =", self.title)
#         print("Author =", self.author)
#         print("Available =", self.is_available)
# book = Book("Python Basics", "ABC")
# book.display_details()
# book.borrow_book()
# book.borrow_book()
# book.return_book()

# q19
# class Employee:
#     def __init__(self, name, salary, department):
#         self.name = name
#         self.salary = salary
#         self.department = department
#     def display_details(self):
#         print("name =", self.name)
#         print("salary =", self.salary)
#         print("department =", self.department)
#     def increase_salary(self):
#         self.salary = self.salary + (self.salary * 0.10)
# emp1 = Employee("Rahul", 30000, "IT")
# emp2 = Employee("Priya", 40000, "HR")
# emp1.display_details()
# emp1.increase_salary()
# print("After salary increase:")
# emp1.display_details()
# emp2.display_details()

# q20
# class BankAccount:
#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.balance = balance
#     def deposit(self, amount):
#         self.balance += amount
#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print("Withdrawal successful")
#         else:
#             print("Insufficient balance")
#     def check_balance(self):
#         print(self.account_holder, "Balance =", self.balance)
# account1 = BankAccount("Riya", 5000)
# account2 = BankAccount("Priya", 8000)
# account1.deposit(1000)
# account1.withdraw(2000)
# account1.check_balance()
# account2.check_balance()

# q21
# student={}
# def add_student():
#     name=input("Enter a students name: ")
#     marks=int(input("Enter your marks: "))
#     student[name]=marks
#     print("Student added")
# print(add_student())
# def search_student():
#     name=input("Enter a name: ")
#     if name in student:
#         print("Marks: ",student[name])
#     else:
#         print("Student not found")
# print(search_student())
# def update_marks():
#     name=input("Enter name: ")
#     if name in student:
#         marks=int(input("Enter new marks: "))
#         student[name]=marks
#         print("Marks updated")
#     else:
#         print("Student not found")
# print(update_marks())
# def percentage():
#     name = input("Enter name: ")
#     if name in student:
#         p=student[name]
#         print("Percentage= ",p,"%")
#     else:
#         print("Student not found")
# while True:
#     print("1.Add students")
#     print("2.Search for a student")
#     print("3.Update marks")
#     print("4.Calculate percentage")
#     print("5.Display the topper")
#     print("6.List students who failed")
#     print("7.Exit")
#     choice = int(input("Enter choice: "))
#     if choice == 1:
#         add_student()
#     elif choice == 2:
#         search_student()
#     elif choice == 3:
#         update_marks()
#     elif choice == 4:
#         percentage()
#     elif choice == 5:
#         topper=max(student)
#         print("Topper =", topper)
#         print("Marks =", student[topper])
#     elif choice == 6:
#         for name,marks in student.items():
#             if marks<35:
#                 print(name,"Failed")
#     elif choice == 7:
#         break
#     else:
#         print("Invalid choice")

# q22
# products = {
#     "Pen": [10, 20],
#     "Book": [50, 10],
#     "Bag": [500, 5]
# }
# cart = {}
# while True:
#     print("1. View Products")
#     print("2. Add Product")
#     print("3. Remove Product")
#     print("4. Calculate Final Bill")
#     print("5. Check Stock")
#     print("6. Exit")
#     choice = int(input("Enter choice: "))
#     if choice == 1:
#         for name, data in products.items():
#             print(name, "Price =", data[0], "Stock =", data[1])
#     elif choice == 2:
#         name = input("Enter product name: ")
#         quantity = int(input("Enter quantity: "))
#         if name in products:
#             if quantity <= products[name][1]:
#                 cart[name] = quantity
#                 products[name][1] -= quantity
#                 print("Product added")
#             else:
#                 print("Not enough stock")
#         else:
#             print("Product not available")
#     elif choice == 3:
#         name = input("Enter product name: ")
#         if name in cart:
#             products[name][1] += cart[name]
#             del cart[name]
#             print("Product removed")
#         else:
#             print("Product not in cart")
#     elif choice == 4:
#         total = 0
#         for name, quantity in cart.items():
#             amount = products[name][0] * quantity
#             print(name, "=", amount)
#             total += amount
#         print("Final Bill =", total)
#     elif choice == 5:
#         name = input("Enter product name: ")
#         if name in products:
#             print("Available Stock =", products[name][1])
#         else:
#             print("Product not available")
#     elif choice == 6:
#         print("Thank you")
#         break
#     else:
#         print("Invalid choice")
    


    





