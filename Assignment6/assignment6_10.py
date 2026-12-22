''' Can a Python function return multiple values? If yes, how does Python handle it internally? 

Yes, Python function can return multiple values.
Internally, Python handles this by automatically packing all the returned values into 
a single tuple object. When you assign the function's output to multiple variables, 
Python unpacks that tuple back into individual values.
'''

# This function return multiple values and it will be treated as a tuple.
def ReturnValues(a,b,c):
    return a,b,c

result = ReturnValues(1,2,3)
print(result) # (1,2,3)
print(type(result)) # <class 'tuple'>

x, y, z = ReturnValues(1,2,3)
print(x) # 1
print(y) # 2
print(z) # 3


