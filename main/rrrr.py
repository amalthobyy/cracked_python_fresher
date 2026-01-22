# l1=lambda x:x[-1]
# x=[1,2,3,4,5,6]
# print(l1(x))

# def sum_average(*args):
#     total=sum(args)
#     average=total/len(args)
#     return total,average
# total ,avg=sum_average(10,20,30,40,50)
# print("sum:",total)
# print("average:",avg)
 
# d1={"a":1,"b":2,"c":5}
# for key in list(d1.keys()):
#     del d1[key]
# print(d1)    

# my_d1={"a":2,"b":3,"c":1,"d":8}
# hight_value=max(my_d1.values())
# print(hight_value)

# my_list=[1,2,3,4,5,6]
# n=4
# nt_element=my_list[n]
# print(nt_element)

# my_list2=[1,2,3,4,5]
# n=4
# y=my_list2.pop(n)
# print(my_list2)
# #tuple update value
# t=(1,2,3)
# y=t+(2,)
# print(y)

# #string reverse in world
# s1="hello saniya"
# h=s1.split()
# c=h[::-1]
# x=''.join(c)
# print(x)

# #second largest number
# def s(sr):
#     y=list(sr)
#     z=[int(i)for i in y]
#     z=z.sort()
#     if len(sr)<2:
#         return None
#     else:
#         return sr[-2]
# sr="12345"
# print(s(sr))    

# dict=[
#    {'name':'saniya','age':21,'place':'pala'},
#    {'name':'saniya',},
#    {'name':'saniya','place':'pala'}


# ]
# check_key="age"
# for d in dict:
#    if check_key not in d:
#       print(d)      


# for i in range(0,6):
#    for j in range(1,i+1):
#       print(j,end="")
#    print()



# for i in range(1,6):
#        for j in range(1,7-i):
#            print(j,end="")
#        print()



# for i in range(1,6):
#    for j in range(1,7-i):
#       print("*",end="")
#    print()


# for i in range(0,6):
#    for i in range(1,i+1):
#       print("*",end="")
#    print()

# list=[1,2,3,4,5,6,7,8,9,10]
# mindpoint=len(list)//2
# first=list[:mindpoint]
# second=list[mindpoint:]
# print("first:",first)
# print("second:",second)

# l=lambda x,y:x*y
# print(l(3,4))

# def upper(fun):
#    def wrapper():
#       result=fun()
#       return result.upper()
#    return wrapper
      
# @upper
# def hello_name():
#    return "hello"
# print(hello_name)
   
# str=["applw","ajhdjhx","dwhu","bdhdyu"]
# filter_name=[s for s in str]
# print(filter_name)
   
# def factorial(n):
#    if n==0:
#       return 1
#    else:
#       return n*factorial(n-1)
#    num=int(input("enter a number."))
#    fact=factorial(num)
#    print("factorial:",fact)


# def s(sr):
#    x=list(sr)
#    y=[int(i)for i in x]
#    y=y.sort
#    if len(sr)<2:
#       return None
#    else:
#      return sr[-2]
# sr='12345667'
# print(s(sr))      


# n=[1,2,3,4,5]
# even_filter=filter(lambda x:x%2==0 ,n)
# print(list(even_filter))

# even_filter1=map(lambda x:x**2,n)
# print(list(even_filter1))


# li=[1,2,3,4,5]
# l2=[1,2,3,4,5,6]
# l3 = []
# for x,y in zip(li,l2):
#    l3.append(x*y)
#    print(l3)

# d= {'a':1,'d':5,'c':6,'h':9}

# for k ,v in d.items():
#     for k1,v1 in d.items():
#         if v < v1:
#             d[k],d[k1]=d[k1],d[k]
# print(d)
# dic ={
#     'amal':1,
#     'manu':2,
#     'krish':9,
#     'saniya':7}
# maxvalue=0
# maxkey=None
# for k,v in dic.items():
#     if maxvalue<v:
#         maxvalue=v
#         maxkey=k
# del dic[maxkey]
# print(dic)                  
string='amal is a good boy elephind is a biug animal '
v='aeiou'
dict={}
for i in string:
    if i in v:
        if i not in dict:
                dict[i]=1
        else:
                dict[i]=dict[i]+1

print(dict)