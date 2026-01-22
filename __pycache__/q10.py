size = int(input("enter the size of the array"))
array1 =[]
for i in range(size):
    value = int(input("enter the elements"))
    array1.append(value)


for i in range(size-1):
    for j in range(size-1-i):
        if array1[j]<array1[j+1]:
            array1[j],array1[j+1] = array1[j+1],array1[j]
print(array1)