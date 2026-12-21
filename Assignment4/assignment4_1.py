'''  Memory Efficiency Test: 
This code shows that the list takes more memory than the tuple. 
Tuples, being immutable, require less overhead, making them a better choice 
for storing fixed data. '''

import sys
import time

# Creating an empty list and tuple
a = []
b = ()

# Assigning values
a = ["Marvellous", "Infosystems", "Pune"]
b = ("Marvellous", "Infosystems", "Pune")

# Checking memory usage
print(sys.getsizeof(a)) # 88 bytes
print(sys.getsizeof(b)) # 72 bytes

''' Tuples have a performance advantage in iterations 
because they are immutable and stored in a contiguous memory block, reducing overhead. '''

# Creating a large list and tuple
a = list(range(100000))
b = tuple(range(100000))

# Timing tuple iteration
start = time.time_ns()
for i in range(len(b)):
    x = b[i]
end = time.time_ns()
print(end - start)

# Timing list iteration
start = time.time_ns()
for i in range(len(a)):
    x = a[i]
end = time.time_ns()
print(end - start)