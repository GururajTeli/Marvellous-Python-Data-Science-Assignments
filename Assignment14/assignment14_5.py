''' Write a lambda function which accepts one number and returns True if number is even 
otherwise False. '''

# Lambda function
ChkEven = lambda x : (x % 2 == 0)

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = ChkEven(Value)

    if (Ans == True):
        print("Number is even")
    else:
        print("Number is odd")

# Entry point of the program
if __name__ == "__main__":
    main()