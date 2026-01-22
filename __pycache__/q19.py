class Add_Array:
    def __init__(self):
        self.result = []


    def getArray(self):
        size = int(input("Enter the size of the array:"))
        array = []
        print("Enter the elements of the array:")
        for i in range(size):
            row = []
            for j in range(size):
                element = int(input(f"Enter element [{i}][{j}]:"))
                row.append(element)
            array.append(row)
        return array
   
    def addArray(self,array1,array2):
        if len(array1) != len(array2) or len(array1[0]) != len(array2[0]):
            print("different size cannot find sum")
        else:
            for i in range(len(array1)):
                row = []
                for j in range(len(array1[0])):
                    row.append(array1[i][j] + array2[i][j])
                self.result.append(row)    


    def displayArray(self):
        if self.result:
            print("Sum of the array1 and array2")
            for row in self.result:
                print(row)


matrix = Add_Array()


array1 = matrix.getArray()
array2 = matrix.getArray()


matrix.addArray(array1,array2)


matrix.displayArray()
