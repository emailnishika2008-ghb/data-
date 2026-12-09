# num=321
# orginal=num
# reverse=0
# while num>0:
#     digit=num%10
#     reverse=reverse*10+digit
#     num=num//10
# if orginal==reverse:
#     print("palondrome")
# else:
#     print("not palondrome")


# for i in range(1,13):
#     print(7,"x",i ,"=",7*i )
# for j in range(1,13):
#      print(3,"x",j,"=",3*j)
# print()

fact=1
num=int(input("enter the number; "))
for i in range(num):
    for j in range(1,1+i):
        fact=j*fact
print(i,"!=",fact)
    
   





    




















