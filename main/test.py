lit=[1,2,4,6,8,9,3]
for i in range (len(lit)):
    for j in range(i+1,len(lit)):
        if lit[i]>lit[j]:
            lit[i],lit[j]=lit[j],lit[i]
print (lit)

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