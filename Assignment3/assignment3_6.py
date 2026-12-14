'''Write a program to display:

- Data type
- Memory address
- Size in bytes

of a variable entered by the user.
'''

from sys import getsizeof

def getVariableDetails():
    Val = input("Enter the value : ")

    print("Data type is : ", type(Val))
    print("Memory address is : ", id(Val))
    print("Size in bytes is : ", getsizeof(Val))

getVariableDetails()