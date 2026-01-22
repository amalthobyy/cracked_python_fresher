# wordn = "my my my  name name name is is is amal amal amal"
# s = wordn.split()
# d = {}
# for i in s:
#     if i not in  d:
#         d[i]=0
#         d[i]=d[i]+1
# print(d)
 
words = "my name is amal and i am from amal also amal"
s = words.split()
d = {}
for i in s:
    if i  not in d:
        d[i]=0
        d[i]=d[i]+1
print(d)     
