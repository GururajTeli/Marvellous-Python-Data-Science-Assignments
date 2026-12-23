''' 3. Write a program which accepts two numbers and prints addition, 
subtraction, multiplication and division. '''

def Addition(No1, No2):
    Result = 0
    Result = No1 + No2
    return Result

def Subtraction(No1, No2):
    Result = 0
    Result = No1 - No2
    return Result

def Multiplication(No1, No2):
    Result = 0
    Result = No1 * No2
    return Result

def Division(No1, No2):
    Result = 0
    Result = No1 / No2
    return Result

# Main function
def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Addition(Value1, Value2) # Calling Addition function
    print("Addition is : ", Ans)

    Ans = Subtraction(Value1, Value2) # Calling Subtraction function
    print("Subtraction is : ", Ans)

    Ans = Multiplication(Value1, Value2) # Calling Multiplication function
    print("Multiplication is : ", Ans)

    Ans = Division(Value1, Value2) # Calling Division function
    print("Division is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()