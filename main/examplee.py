a = [1,2,3,4,5,6,7,8,9,10]
b = map(lambda x : x*x ,a)
print(list(b))
def facto(n):
    if n==0:
        return 1
    else:
        return n* facto(n-1)
n = 5
print(facto(n)) 
t = (1,2,3,4,5)
t = t+(6,)
print(t)