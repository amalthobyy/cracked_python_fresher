def f(n):
    temp = 1
    
    for i in range(1,n+1):                                                      
        temp = temp*i
    print(temp) 

f(5)

x =0
while True:
    print(x)
    x+=1
    
li=[1,1,2,2,7,3,3,4,5,2,8,8,3,6]
s= set(li)
unique= list(s)
print (unique)
numbers=[]
count =0
while True:
    num= int(input('enter a number in between 5 to 25'))
    if num<=25 and num>=5:
        numbers.append(num)
        count=count+1
    else:
        print('enterd number is not vaild')
        if count>=5:
            break
print(numbers)
d = {'a': 1, 'd': 5, 'c': 6, 'h': 9}
for k,v in d.items():
    for k1,v1 in d.items():
        if v>v1:
            d[k],d[k1]=d[k1],d[k]
print(d)            
li=[1,2,[3,4],[6,7,8,9]]
ans=[]

for i in range(len(li)-1,-1,-1):
    if type(li[i]) == list:
        res=li[i]
        for j in range(len(res)-1,-1,-1):
            ans.append(res[j])
    else:
        ans.append(li[i])
print(ans)

n=[1,2,3,4,5]
even_filter=filter(lambda x:x%2==0 ,n)
print(list(even_filter))

even_filter1=map(lambda x:x**2,n)
print(list(even_filter1))

dictt={'amal':20,'krish':25,'saniya':30,'manu':70}
for k,v in dictt.items():
    print(k,v)
emp={}
name=['amal','krish','saniya','manu']
salary=[50000,20000,500,10000]
for i in range(len(name)):
    key=name[i]
    value=salary[i]
    emp[key]=value
print(emp)    
employee={}
name=['amal','krish','saniya','manu']
salary=[50000,20000,500,10000]
ziped=zip(name,salary)

print (dict(ziped))

lit=['amal',1,2,3,4,4,'akans']
lit2=[]
for i in lit:
    if isinstance(i,str):
        lit2.append(i)
# print (lit2)  

litt=[1,12,34,12,34,6,5,8,43,1,23]
litt_even=filter(lambda x:x%2==0,litt)
print(list(litt_even))
def f(n):
    count=1
    for i in range(1,n+1):
        count=count*i
    print(count)
f(5)
login={'amal':'123@123','aju':'abc@123','merlyn':'asd123@'}
username=input('enter the username')
if username in login.keys():
    password = input('enter the password')
    if password==login[username]:
        print(f'greetings from utopia { username}')
    else:
        print('hey recheck the pass')


else:
    print('enter a valid username')

def f(n):
    temp=1
    for i in range(1,n+1):
        temp =temp*i
    print(temp)
f(5)    
def sum(n,m):
    sum=0
    sum=n+m
    return(sum)
print(sum(10,30) )       
   


       

 