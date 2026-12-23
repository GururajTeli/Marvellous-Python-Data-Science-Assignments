''' 2. Write a program which accepts one number and prints count of digits in that number.

Input: 7521
Output: 4 '''

def GetDigitsCount(No):
    Cnt = 0

    while (No > 0):
        No = No // 10 # Floor division
        Cnt = Cnt + 1

    return Cnt

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = GetDigitsCount(Value) # Calling GetDigitsCount function

    print("Count of digits : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()