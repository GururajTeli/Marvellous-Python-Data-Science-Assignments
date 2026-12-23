''' 4. Write a program which accepts one number and prints reverse of that number.

Input: 123
Output: 321 '''

def GetReverseNumber(No):
    Result = 0

    while (No > 0):
        Rem = No % 10
        Result = Result * 10 + Rem
        No = No // 10

    return Result

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = GetReverseNumber(Value) # Calling GetReverseNumber function

    print("Reverse number is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()