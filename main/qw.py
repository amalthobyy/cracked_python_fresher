k=[1,2,32,34,4,54,5,6,6,4,4,4,4,4]
g=[1,2,3,4,5,6,7,78,8,8,8]
result =[]
for i in k:
    if i in g:
        result.append(i)
print(set(result))
p=[1,2,3,4,5,6,7,8,9,10]
d=list(map(lambda x:x**2,p))
print(d)
class adds:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        return self.a+self.b
class adding(adds):
    def __init__(self,c,b):
        self.c=c
        self.b=b
    def add(self):
        return self.c+self.b
asd=adding(12,13) 
z=asd.add()
print(z) 
a = ["apple","orenge","banana","grape"]     
b={i :len(i) for i in a}
res={x: a.count(x) for x in a}  
print(b)
print(res)
