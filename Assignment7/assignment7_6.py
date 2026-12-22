''' Can a function return another function? Explain conceptually. 

Yes, a function can return another function in Python. 

To return a function, you return the function's name without parentheses. 
Including parentheses calls the function and returns its result instead of
returning the function itself.
'''

def OuterFunction():
    def InnerFunction():
        return "Inside inner function"

    # Return the function object itself (no parentheses)
    return InnerFunction

# Store the returned function in a variable
Result = OuterFunction()

# Call the returned function
print(Result())