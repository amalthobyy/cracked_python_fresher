# lite=[1,1,2,2,3,3,4,5,6,7,3,4,5,6,8,9]

# for i in range(len(lite)):
#     j=i+1
#     while j < len(lite):
#        if lite[i]==lite[j]:
#           lite.pop(j)
#     else:
#         j += 1
# print(lite)            

# list=[1,2,3,4,5,6,7,8,9]
# max=0
# for i in list:
#     if max < i:
#         max= i

lil='amal is a good boy u e'
vo='aeiou'
dit={}
for i in lil:
    if i in vo:
        if i  not in dit:
            dit[i]=1
        else:
            dit[i]=dit[i]+1 
print(dit)               
dict={'a':1,'b':2,'c':3,'d':5}
maxvalue=0
maxkey=None
for k,v in dict.items():
    if maxvalue<v:
        maxvalue=v
        maxkey=k  
del  dict[maxkey]    
print(dict)   

liy=[1,2,3,4,5,6]
x1=0
x2=0
for i in liy:
    if i>x1:
        x2=x1
        x1=i
    if i<x1 and i>x2:
        x2=i
print(x2)

lity=[1,2,3,4,5,6,7]
i=0
while i<len(lity)//2:
    lity[i],lity[len(lity)-i-1]=lity[len(lity)-1-i],lity[i]
    i+=1
print(lity)
def dec():
    def wraper(*args):
        print('hai')
           