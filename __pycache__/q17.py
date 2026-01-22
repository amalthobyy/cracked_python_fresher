
num1 = int(input("enter 1st number"))
num2 = int(input("enter 2nd number"))
num3 = int(input(" press 1 for addition, press 2 for substraction ,press 3 for multiplication , press 4 for division"))

 
def addition(num1,num2):
   return  num1+num2
def substraction(num1,num2):
   return  num1-num2
def multiplication(num1,num2):
   return  num1*num2
def divition(num1,num2):
   return  num1/num2

if num3 == 1:
   sum = addition(num1,num2)
   print (sum)   

elif num3 ==2:
   sum = substraction(num1,num2)
   print (sum)  
elif num3 ==2:
   sum = multiplication(num1,num2)
   print (sum)  
elif num3 ==2:
   sum = divition(num1,num2)
   print (sum) 
else:
   print("invalid number") 