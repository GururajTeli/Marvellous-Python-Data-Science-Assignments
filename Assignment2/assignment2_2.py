a = 10
b = 10

# Immutable objects share memory
print(id(a)) # 140715241678384, same memory address
print(id(b)) # 140715241678384, same memory address

a = [10]
b = [10]

# Lists are mutable, Seperate memory is allocated
print(id(a)) # 2204359195840, different memory address
print(id(b)) # 2204361327680, different memory address