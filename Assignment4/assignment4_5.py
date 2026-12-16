s = "Python"
print(id(s))

''' This line will create a new object, and the variable s will point to the new object, "Python3". 
Therefore, its ID will change. '''
s = s + "3"
print(id(s))