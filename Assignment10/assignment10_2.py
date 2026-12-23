''' 2. Write a program which accepts one number and prints sum of first N natural numbers.

Input: 5
Output: 15 '''

def GetSum(No):
    Result = 0
    Result = (No * (No + 1)) / 2
    return int(Result)

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = GetSum(Value) # Calling GetSum function

    print("Sum of first " + str(Value) + " natural numbers is : " + str(Ans))

# Entry point of the program
if __name__ == "__main__":
    main()