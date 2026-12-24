# Write a lambda function which accepts one number and returns square of that number.

# Lambda function
Square = lambda x : x * x

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = Square(Value)
    print("Square of the number is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()