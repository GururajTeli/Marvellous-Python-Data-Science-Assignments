''' 3. Write a program which accepts one number and prints factorial of that number.

Input: 5
Output: 120 '''

def GetFactorial(No):
    Result = 1

    if(No == 0):
        return 1

    while (No >= 1):
        Result = Result * No
        No = No - 1

    return Result

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = GetFactorial(Value) # Calling GetFactorial function

    print("Factorial is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()