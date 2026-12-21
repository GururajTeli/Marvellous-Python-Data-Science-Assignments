# Reference Counting

# a and b both refer to same list in memory.
a = [1,2,3]
b = a

print(id(a), id(b)) # Same ID -> both point to same list

b.append(4) # Changing b also changes a, because both share same reference.
print(a)
print(b)

# Memory Optimization with Small Integers
x = 10
y = x

if id(x) == id(y):
    print("x and y refer to same object")

'''When x is changed, Python creates a new object (11) for it. 
The old link with 10 breaks, but y still refers to 10. '''
x += 1

if id(x) != id(y):
    print("x and y do not refer to the same object")