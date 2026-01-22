# class product:
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def __add__(self,other):
#         total=self.a+other.a+self.b+other.b
#         print(total)
        
# p1=product(1,2)
# p2=product(3,4)   
# p1+p2 
# class a:
#     def __init__(self):
#         print('hai')
#     def add(self):
#         print('classa')
# class b(a):
#     def add(self):
#         print('classb') 
# c = b()
# c.add()
# x=a()
dit={'a':1,'b':2,'c':4,'d':3}
maxvalue=0
maxkey=None
for k,v in dit.items():
    if  maxvalue<v:
        maxvalue = v
        maxkey=k
del dit[maxkey]
print(dit)
lit=['apple','banana','grape','orange','watermellon']
a,b,*c=lit
print(a,b,c)
def amal(name):
    def inner():
        print(name)
    return inner

a=amal('akash')
a() 
litt=[1,2,3,4,45,6]
d=len(litt)//2
print(litt[d:])
arry=[1,2,3,'amal','ema','krish']
arry2=[i for i in arry if type(i)==str ]
print(arry2)
a=2
b=4
c=8
u=[a,b,c]
print(u)