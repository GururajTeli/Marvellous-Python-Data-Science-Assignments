''' Explain the difference between:

return x
return x, y
return 

'''

def GetSquare(Value):
    x = Value * Value
    return x # returns single value

Result = GetSquare(4)
print(Result)

# This function return multiple values and it will be treated as a tuple.
def ReturnValues(x,y):
    return x, y

Result = ReturnValues(1,2,3)
print(Result) # (1,2,3)
print(type(Result)) # <class 'tuple'>


def Add(No1, No2):
    return  # returns None

Result = Add(1, 2)
print(Result)