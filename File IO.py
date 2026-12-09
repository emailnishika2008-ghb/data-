# with open("parctice.txt","w") as f:
#     f.write(" Hi  everyone \n we are learning file I/O\n using java \n i like programming in java")
    
# with open("practice.txt","r") as f:
#     data=f.read()

# new_data=data.replace("java","python")
# print(new_data)
# with open("practice.txt")as f:
#     data=f.read()

# count=0
# with open("parctice.txt","r") as f:
#     data=f.read()
#     nums=data.split(",")
#     for val in nums:
#         if (int(val)%2==0):
#             count +=1
# print(count)
# def check_word():
#     word="learning"
#     with open("practice.txt") as f:
#         data=f.read()
#     if (data.find(word)):
#         print("found")
#     else:
#        print("not found")  

# def check_line():
#     word="learning"
#     data= True
#     line_no=1
#     with open("practice.txt","r") as f:
#         while data:
#             data=f.readline()
#             if(word in data):
#                 print(line_no)
#                 return
#             line_no +=1 
#     return -1    

# print(check_line())





