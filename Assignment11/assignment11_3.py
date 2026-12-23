''' 3. Write a program which accepts one number and prints sum of digits.

Input: 123
Output: 6 '''

def GetDigitsSum(No):
    Result = 0

    while (No > 0):
        Rem = No % 10
        Result = Result + Rem
        No = No // 10 

    return Result

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = GetDigitsSum(Value) # Calling GetDigitsSum function

    print("Sum of digits is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()