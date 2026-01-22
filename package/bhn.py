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