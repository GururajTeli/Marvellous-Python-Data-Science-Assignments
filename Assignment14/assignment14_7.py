# Write a lambda function which accepts one number and returns True if divisible by 5.

# Lambda function
ChkDivisible = lambda x : (x % 5 == 0)

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = ChkDivisible(Value)

    if (Ans == True):
        print("Number is divisible by 5")
    else:
        print("Number is not divisible by 5")

# Entry point of the program
if __name__ == "__main__":
    main()