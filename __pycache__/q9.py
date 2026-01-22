size = int( input("Enter the size of array"))
array1 = []
array2 = []
for i in range(size):
    value = int(input("enter the values "))
    array1.append(value)
print (array1)
for value in array1:
    array2.append(value)
print (array2)
array2.append(60)
array2.append(70)
print(array2)

