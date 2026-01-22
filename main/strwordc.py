# words = "my name is amal and i am from amal also amal"
# s = words.split()
# d = {}
# for i in s:
#     if i  not in d:
#         d[i]=0
#     d[i]=d[i]+1
# print(d)     
# myString= 'my name is amal'
# s=myString.split()
# print(len(s))

str ='focus on your goals'
s = str.split()
d ={}
for i in s:
    if i not in d:
        d[i]=0
        d[i]=d[i]+1
print (d)



class a:
    def __init__(self,name, year):
        self.name= name
        self.year=year
    def greetings(self):
        print("hello")    
c1= a('mg',2007)
print(c1.name,c1.year)
c1.greetings()

def fact(n):
    temp=1
    for i in range(1,n+1):
        temp = temp*i
    print(temp)
fact(5)        
    
        
