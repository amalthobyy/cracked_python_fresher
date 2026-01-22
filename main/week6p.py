li =[1,2,[3,4],[7,8,9]]
# d = {'a': 1, 'd': 5, 'c': 6, 'h': 9}
ans=[]

for i in range(len(li)-1,-1,-1):
    if type(li[i]) == list:
        res=li[i]
        for j in range(len(res)-1,-1,-1):
            ans.append(res[j])
    else:
        ans.append(li[i])

print(ans)

def hellow_fun():
    print('hellow function')
hellow_fun()
def hel(greetings):
    return'{},function'.format(greetings)
print (hel('hi'))

for i in range(1,6):
    for j in range(1,6):
        print('a',end='')
    print()
for i in range(1,6):
    for j in range(1,1+i):
        print('a',end='')
    print()
i =1
limit=5
while i<=5:
    k=1
    while k<=(limit-i):
        print(' ',end='')
        k=k+1
    j=1
    while j<i+1:
        print('*',end=' ')
        j=j+1
    print()
    i=i+1  
    
list=[1,2,3,4,5,6]
i=1

