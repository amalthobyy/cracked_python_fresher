lit=[1,2,3,4,5,6]
litt=[ i**2 if i%2==0 else i**3  for i in lit ]
print(litt)
dit={1:1,2:2,3:3}
ditt={k**2 :v**3 for k,v in dit.items()}
print(ditt)