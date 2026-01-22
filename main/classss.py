# class car:
#     def __init__(self,name,year):
#         self.name = name 
#         self.year = year
         

# c1 = car('mg','2007')   
# print (c1.name,c1.year)      


# lit=[1,2,4,6,8,9,3]
# for i in range (len(lit)):
#     for j in range(i+1,len(lit)):
#         if lit[i]>lit[j]:
#             lit[i],lit[j]=lit[j],lit[i]
# print (lit)

# l1=[4,5,6,7,8]
# l2=[1,2,3,4,5]
# l3=[4,10,18,28,40]
# l4=[x*y for x,y in zip(l1,l2)]
# print(l4)

# a =10
# b= 20 
# c = 30
# avg =a+b+c/3
# print(avg) 
# class amal:
#     def __init__(self,name,brand):
#         self.name= name
#         self.brand=brand

# x1 = amal('funda','saniya')  
# print (x1.name,x1.brand)  

# dict={'amal':18,'manu':35}
# del dict['manu']  
# print(dict)  

# list=[i for i in range(1,100) if i%2==0]
# print(list)

# tup={1,2,3,4,5}
# tup2={1,2,3,6,7}
# tup3 = tup.intersection(tup2)
# print(tup3)
# a=lambda x:x**2
# print(a(10)) 
                                    
# h = '12345'
# n = list(h)
# max = 0
# for i in range(len(n)):
#     if int(n[i]) > max:
#         max = int(n[i])
# print(max)
# str='amal is a good boy elephind is a biug animal'
# v='aeiou'
# dict={}
# for i in str:
#     if i in v:
#         if i not in dict:
#                 dict[i]=1
#         else:
#                 dict[i]=dict[i]+1

# print(dict)
li=[1,2,3,4,5,6,7,8,7]
li1=[]
for i in li:
    if i not in li1:
        li1.append(i)
print (li1)

