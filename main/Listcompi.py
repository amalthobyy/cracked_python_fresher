x1 = [1,2,3,4]
y1 = [1,2,3,4]

z = [x+y for x,y in zip(x1,y1)]
print(z)

arr = [1,2,2,3,4,4,4,6,7,7]
dup = []
for i in arr:
    if i not in dup:
        dup.append(i)
print(dup)
arrr = [1,2,3,4,5,77,99,20]
a = 1
for i in arrr:
    if i%2!=0 and i>=a:
        a =i
print(a)

a = "hello world"
r = a.split()
s = r[-1]+" "+r[0]
print (s)


l = [i for i in range(1,10) if i%2==0]
print (l)

a = "hai vro"
c = a.replace("v","b")
print (c)

dit = {'name':'amal','age':30}
dit['place']=  'chavakade'
for x in dit:
    print(x)

list = [1,2,3,4,5]
list.insert(2)
print(list)


f = lambda x,y:x/y
print(f(10,2))