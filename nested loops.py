# for num in range(2, 101):
#     count = 0
#     for i in range(1, num+1):
#         if num%i==0:
#             count=count+1
#     if count==2:
#         print(num, end=" ")

# for i in  range(1,11):
#     print("table of " , i)
#     for j in range(1,11):
#         print(i,"x",j,"=",i*j)
#     print()

# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end='')
#     print()

# num =938475
# largest= 0
# while num>0:
#     digit = num % 10
#     if digit>largest:
#         largest=digit
#     num = num//10
# print(largest)

# for i in range(1, 1001):
#     num=i
#     sum=0
#     while num > 0:
#         digit=num % 10
#         sum=sum + digit**3
#         num=num//10
#     if sum==i:
#         print(i,end=" ")

correct = 8
guess = int(input("enter your guess: "))
while guess != correct:
    print("wrong guess try again")
    guess = int(input("enter again: "))
print("correct guess")


    