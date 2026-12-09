# q1
# def largest_num(a,b,c=0):
#     if a>b and a>c:
#         print(" a is largest")
#     else:
#         b>a and b>c
#         print("b is largest")

# largest_num(3,4)
# q2
# def armstrong_num(n):
#     num=n
#     a=0
#     while num>0:
#         digit = num%10
#         a=a+digit**3
#         num=num//10
#     if a==n:
#         print("arm strong")
#     else:
#         print("not arm strong")
# armstrong_num(153)
# q3
# def count_digit(n):
#     count=0
#     while n>0:
#         count=count+1
#         n=n//10
#     print(count)
# count_digit(123)

# q4
# def square_num(n):
#     a=n*n
#     print(a)
# square_num(10)

# q5
# def count_num(n):
#     if n==0:
#         return 0
#     return 1+count_num(n//10)
# a=123  
# count_num(a)
# print(count_num(a))

# q6
# def count_even(n):
#     if n==0:
#         return 0
#     return 1+count_even(n%2==0)
# a=123
# count_even(a)
# print(count_even(a))

# q7
# def leap_year(n):
#     if n==0:
#         return 0
#     return leap_year(n%4==0)
# n=int(input("enter a year: "))
# if n%4==0:
#     print("leap year")
# else:
#     print("not a leap year")
# q8
# def sum_natural(n):
#     i = 1
#     total = 0
#     while i <= n:
#         total = total + i
#         i = i + 1
#     print(total)
# sum_natural(5)


# def sum_natural(n):
#     total = 0
#     for i in range(1, n + 1):
#         total = total + i
#     print(total)
# sum_natural(5)



