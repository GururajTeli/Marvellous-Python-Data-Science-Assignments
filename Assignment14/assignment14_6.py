''' Write a lambda function which accepts one number and returns True if number is odd 
otherwise False. '''

# Lambda function
ChkOdd = lambda x : (x % 2 != 0)

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = ChkOdd(Value)

    if (Ans == True):
        print("Number is odd")
    else:
        print("Number is even")

# Entry point of the program
if __name__ == "__main__":
    main()