# Q1
# set={"apple","banana","orange","kiwi","mango"}
# print(set)
# set.add("pear")
# set.remove("kiwi")
# print(set)
# Q2
# A = {1, 2, 3, 4, 5}
# B = {4, 5, 6, 7, 8}
# print(A.union(B))
# print(A.intersection(B))
# print(A.difference(B))

# list=[1, 2, 2, 3, 4, 4, 5]
# num=set(list)
# lst=[]
# for i in num:
#    lst.append(i)
# print(lst)
#  Q1
# student={
#     "name":"jheel",
#     "age":"18",
#     "course":"B.com"

# }
# print(student)

# Q2
# student={
#     "name":"jheel",
#     "age":"18",
    
# }
# student["course"]="B.com"
# student.update(student)
# print(student)
# student["name"]="nishika"
# print(student)
# student["age"]="18"
# del student["age"]
# print(student)
# Q3
# item={
#     "pen": 10, 
#     "notebook": 40,
#     "eraser": 5

# }
# print(max(item.values()))
# q4
# text=input("enter a word: ")
# count={}
# for char in text:
#    if char in count:
#       count[char]+=1
#    else:
#       count[char]= 1
# print(count)
# q5
# students = {
#     "bhoomi": 75,
#     "riya": 40,
#     "jheel": 50,
#     "nishika": 20
#  }
# for name,marks in students.items():
#    if marks>=40:
#       print(name,"pass")
#    else:
#        print(name,"fail")

# q6
# dict1={
#     "name":"nihhika",
#     "age": 18
# }
# dict2={
#     "roll no.": 50,
#     "course":"Bsci IT"
# }
# dict1.update(dict2)
# print(dict1)



# q7
# str=input("enter a word:")
# words=str.split()
# text=set(words)
# print(text)


# num=int(input("enter a number:"))
# orginal=num
# sum=0
# while num >0:
#     digit=num%10
#     sum=sum+digit**3
#     num=num//10
# if sum==orginal:
#     print("armstrong")
# else:
#     print("not armstrong")

# str=input("enter a word:")
# count=0
# for i in str:
#     if i=="a"or i=="e"or i=="i"or i=="o"or i=="u":
#      count=count+1

# print(count)

# a=input("enter a user name:")
# b=input("password:")
# if a=="nishika" and b=="password":
#     print("login succesful")
# else:
#     print("invaild credentials")

# num=int(input("enter a number: "))
# orginal=num
# sum=0
# while num>0:
#     digit=num%10
#     sum=sum+digit**3
#     num=num//10
# if orginal==sum:
#     print("armstrong")
# else:
#     print("not an armstrong")

# numbers=[2,5,8,11,14,17]
# even=0
# odd=0
# for i in numbers:
#     if i%2==0: 
#      even=even+1
#     else:
#      odd=odd+1
# print("even:",even)
# print("odd:", odd)
    
# numbers=[5,10,15,20]
# print(sum(numbers))

# a=0
# b=1
# for i in range(11):
#     print(a)
#     c=a+b
#     a=b
#     b=c

# dict1={
#     "name":"nishika",
#     "age": 18
# }
# dict2={
#     "roll no.": 50,
#     "course":"Bsci IT"
# }
# a={**dict1,**dict2}
# print(a)

# num=int(input("enter a number: "))
# fact=1
# for i in range(1,num+1):
#     fact=fact*i
# print("fact:","!", fact)

# s=set()
# for i in range(1,6):
#     num=int(input("enter a number: "))
#     s.add(num)
# print(s)

# fruits = {"Apple", "Banana", "Mango", "Orange"}
# if "Banana" in fruits:
#     print("Banana is present")
# else:
#     print("Banana is not present")

# set1 = {1, 2, 3, 4}
# set2 = {4, 3, 2, 1}
# if sum(set1) == sum(set2):
#     print("Both sets are equal")
# else:
#     print("Both sets are not equal")

# a=int(input("enter a number: "))
# b=int(input("enter a number: "))
# c=int(input("enter a number: "))
# d=int(input("enter a number: "))
# e=int(input("enter a number: "))
# sum=a+b+c+d+e
# if sum%2==0:
#     print("even")
# else:
#     print("odd")

# for i in range(1,6):
#     for j in range(1,1+i):
#      print(i,end="")
#     print()

a=int(input("enter a number: "))
num=a.split()
b=[]
for a in num:
    if num.count(num)>1 and num not in b:
        b.append(num)
    print(b)
        
    


    




    

















    
   


   
   
   
   
   


   
    


