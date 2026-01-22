li=[1,3,6,10,12,15]
c=0
a=0
b=[]
for i in li:
    if i%2==0 and i%3==0:
        a +=i
        c +=1
print (int(a/c))   
            
    
