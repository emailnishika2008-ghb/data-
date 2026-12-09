# q1
# cities=["mumbai","pune","delhi"]

# def print_len(list):
#     print(len(list))

# print_len(cities)

# q2
# name=["jheel","nishi","nishika","payal"]
# course=["b.com","b.sci","bsci It","cs"]

# def print_len(list):
#     for item in list:
#         print(item,end=" ")

# print_len(course)

# q3
def cal_fact(n):
    if n==0 or n==1:
        return 1
    return n*cal_fact(n-1)

cal_fact(5)

# q4
# def convert(usd_value):
#     inr_value=usd_value*83
#     print(usd_value,"usd value=",inr_value,"inr value")

# convert(10)