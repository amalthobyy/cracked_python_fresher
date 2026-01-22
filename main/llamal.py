string ='amal is a good boy'
vo='aeiou'
dit={}
for i in string:
    if i in vo:
        if i not in dit:
            dit[i]=1
        else:
            dit[i]=dit[i]+1    
print (dit)            

li=[1,32,4,6,'amal','sih',2]
sum=0
for i in li:
    if  isinstance(i,int)==True:
        sum=sum+i
print(sum)   
dict3= {
    'a':3,
    'b':7,
    'c':9,
    'd':2

    }
maxvalue=0
maxkey=None
for k,v in dict3.items():
    if maxvalue<v:
        maxvalue=v
        maxkey=k
del dict3[maxkey] 
print (dict3)       
li3=[1,2,3,4,5]
s_index=0
e_index=len(li3)-1
while s_index<e_index:
    li3[s_index],li3[e_index]=li3[e_index],li3[s_index]
    s_index+=1
    e_index-=1
print(li3)    
words = "my name is amal and i am from amal also amal"
s = words.split()
d = {}
for i in s:
    if i  not in d:
        d[i]=0
    d[i]=
    d[i]+1
print(d)     
class parent:
    def mymeth(self):
        print('calling parent')
class child(parent):
    def mymeth(self):
        print('calling child')
c = child()
c.mymeth()

class a:
    a=10
class b(a):
    a=15
obj=b()
print(obj.a)
              