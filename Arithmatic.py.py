num=0
reverse=0
orginal=num
while num>0:
     digit=num%10
     reverse=reverse*10+digit
     num=num//10
if orginal==reverse:
   print("*" *num)



    

    
    


    
