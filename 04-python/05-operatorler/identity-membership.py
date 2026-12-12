#identity
x = [10,20,30] 
y = [10,20,30] 
z = y

print(x == y)
print(x is y)
print(x is not y)

print(z is y)
print(z is not y)

#membership
print(10 in x)
print(10 not in x)
print(40 not in x)