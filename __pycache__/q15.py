


def	getArray():
    arr = []
    size = int(input("enter the size of the array"))
    for i in range(size):
        value = int(input("enter values"))
        arr.append(value)
    return arr

def displayArray(arr1):
    print (arr1)

def main():
    arr1  = getArray()
    displayArray(arr1)

main() 