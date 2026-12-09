a=int(input("enter first number "))
b=int(input("enter second number "))
sum=a+b
print("addtion : " ,  sum )

a=int(input("enter first number "))
b=int(input("enter second number "))
diff=a-b
print("subtraction : " , diff )

a=int(input("enter first number "))
b=int(input("enter second number "))
mul=a*b
print("muultiplication : " , mul )

a=int(input("enter first number : "))
b=int(input("enter second nubmber : "))
div=a/b
print("division : " , div )


base=float(input("enter base : "))
hight=float(input("enter hight :"))
area=0.5*base*hight
print("area of triangle : " , area )

num=int(input("enter a number :"))
if num % 2==0:
    print("even number")
else:
    print("odd number")

num=int(input("enter a number "))
for i in range(1,11):
    print(num,"x", i, "=",num *i)

num=int(input("enter a number "))                                                                                                                               
orginal=num
reverse=0
while num>0:
    digit=num%10
    reverse=reverse*10+digit
    num=num//10
if orginal==reverse:
  print("palindrome number")
else:
 print("not palindrome number")