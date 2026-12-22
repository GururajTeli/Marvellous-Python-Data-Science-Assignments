# What is the difference between local variables and global variables?

def Fun():
    x = 100 # local variable
    print(x)

Fun()

y = 200 # global variable

# Modifying global variable inside function
def Gun():
    global y
    y = y + 1
    print(y)

Gun()
print(y)