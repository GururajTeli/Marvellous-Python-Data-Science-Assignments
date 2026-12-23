''' 3. Write a program which accepts one number and prints square of that number.

Input: 5
Output: 25 '''

def GetSquare(No):
    return No * No

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = GetSquare(Value) # Calling GetSquare function
    
    print("Square of the number is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()