# q2
# a=int(input("enter 1st number= "))
# b=int(input("enter 2nd number="))
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)

# q3
# num = int(input("enter a number: "))
# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")

# q4
# num1 = int(input("enter first number: "))
# num2 = int(input("enter second number: "))
# num3 = int(input("enter third number: "))
# if num1 >= num2 and num1 >= num3:
#     print("largest =", num1)
# elif num2 >= num1 and num2 >= num3:
#     print("largest =", num2)
# else:
#     print("largest =", num3)

# q5
# year = int(input("enter a year: "))
# if year%4==0:
#     print("leap year")
# else:
#     print("not a leap year")

# q6
# for i in range(1,101):
#     print(i)

# q7
# num = int(input("enter a number: "))
# for i in range(1,11):
#     print(num,"x", i,"=",num*i)

# q8
# n = int(input("enter a number: "))
# sum = 0
# for i in range(1,n+ 1):
#     sum =sum+i
# print("Sum =", sum)

# q9
# num = int(input("enter a number: "))
# count = 0
# while num > 0:
#     num = num // 10
#     count = count + 1
# print("number of digits =", count)

# #q10
# num = int(input("enter a number: "))
# reverse = 0
# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10
# print("reverse =", reverse)

# q11
# num = int(input("enter a number: "))
# original = num
# reverse = 0
# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10
# if original == reverse:
#     print("palindrome")
# else:
#     print("not palindrome")

# q12
# num = int(input("enter a number: "))
# count = 0
# while num > 0:
#     digit = num % 10
#     if digit % 2 != 0:
#         count = count + 1
#     num = num // 10
# print("odd digits =", count)

# q13
# num = int(input("enter a number: "))
# count = 0
# for i in range(1, num + 1):
#     if num % i == 0:
#         count = count + 1
# if count == 2:
#     print("prime number")
# else:
#     print("not a prime number")

# q14
string = input("enter a string: ")
count= 0
for i in string:
    if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
        count = count + 1
print("number of vowels =", count)

# q15
# string = input("enter a string: ")
# reverse = ""
# for i in string:
#     reverse = i + reverse
# print("reverse =", reverse)

# q16
# string = input("Enter a string: ");;
# reverse = ""
# for i in string:
#     reverse = i + reverse
# if string == reverse:
#     print("palindrome")
# else:
#     print("not palindrome")

# q17
string = input("Enter a string: ")
for i in string:
    count = 0
    for j in string:
        if i == j:
            count = count + 1
    print(i, ":", count)

# Q18
# sentence = input("enter a sentence: ")
# words = sentence.lower().split()
# duplicate = []
# for i in words:
#     if words.count(i) > 1 and i not in duplicate:
#         duplicate.append(i)
# print(duplicate)

# q19
# numbers = []
# for i in range(5):
#     num = int(input("Enter number: "))
#     numbers.append(num)
# largest = numbers[0]
# smallest = numbers[0]
# for i in numbers:
#     if i > largest:
#         largest = i
#     if i < smallest:
#         smallest = i
# print("largest =", largest)
# print("smallest =", smallest)

# q20
# numbers = [1, 2, 2, 3, 4, 4, 5]
# numbers = set(numbers)
# print(numbers)

# q21
# numbers = [10, 25, 5, 40, 30]
# largest = numbers[0]
# second = numbers[0]
# for i in numbers:
#     if i > largest:
#         second = largest
#         largest = i
#     elif i > second and i != largest:
#         second = i
# print("Second largest =", second)

# q22
# set1 = {1, 2, 3, 4}
# set2 = {3, 4, 5, 6}
# print("Union =", set1.union(set2))
# print("Intersection =", set1.intersection(set2))
# print("Difference =", set1.difference(set2))

# q24
# student = {
#     "name": "Nishika",
#     "age": 18,
#     "course": "BSc IT",
#     "marks": 85
# }
# print(student["name"])
# print(student["age"])
# print(student["course"])
# print(student["marks"])

# # q25
# marks = {"rahul":78, "priya":92, 'amit':85, 'sneha':95}
# highest = 0
# for i in marks:
#     if marks[i] > highest:
#         highest = marks[i]
#         name = i
# print(name)
# print(highest)

# # q26
# sentence = input("Enter sentence: ")
# words = sentence.split()
# count = {}
# for i in words:
#     if i in count:
#         count[i] = count[i] + 1
#     else:
#         count[i] = 1
# print(count)


# # q27
# def factorial(num):
#     fact = 1
#     for i in range(1, num + 1):
#         fact = fact * i
#     return fact
# print(factorial(5))

# q28
# def sum_digits(num):
#     sum = 0
#     while num > 0:
#         digit = num % 10
#         sum = sum + digit
#         num = num // 10
#     return sum
# print(sum_digits(1234))

# q29
# def factorial(num):
#     fact = 1
#     for i in range(1, num + 1):
#        fact = fact * i
#     return fact
#     print(factorial(5))

# q30
# def count(num):
#     if num == 0:
#         return 0
#     else:
#         return 1 + count(num // 10)
# print(count(12345))

# q37
# class Student:
#     def __init__(self,name,age,course):
#         self.name=name
#         self.age=age
#         self.course=course

# s1=Student("nishika",18,"BSCI IT")
# print("name- ",s1.name)
# print("age- ",s1.age)
# print("course- ",s1.course)

# s2=Student("riya",18,"B.COM")
# print("name- ",s2.name)
# print("age- ",s2.age)
# print("course- ",s2.course)

# q38
# class BankAccount :
#     def __init__(self,account_holder,balance):
#         self.account_holder=account_holder
#         self.balance=balance
#     def deposit(self,amount):
#         self.balance+=amount
#         print("deposit=",amount)
#     def withdraw(self,amount):
#             self.balance-=amount
#             print("withdraw=",amount)        
#     def final(self):
#         return self.balance
# b1=BankAccount("Nishi",10000)
# print(b1.account_holder,b1.balance)
# b1.deposit(500)
# b1.withdraw(200)
# print(b1.final)
# b2=BankAccount("Ishi",50000)
# print(b2.account_holder,b2.balance)
# b2.deposit(500)
# b2.withdraw(200)
# print(b2.final)

# q40
# def get_day(day):
#     match day:
#         case 1:
#             return "monday"
#         case 2:
#             return "tuesday"
#         case 3:
#             return "wednesday"
#         case 4:
#             return "thursday"
#         case 5:
#             return "friday"
#         case 6:
#             return "saturday"
#         case 7:
#             return "sunday"
#         case _:
#             return "invalid day"
# print(get_day(5))


