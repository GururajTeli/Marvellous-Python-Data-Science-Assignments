# Write a lambda function which accepts two numbers and returns addition.

# Lambda function
Addition = lambda x, y : x + y

# Main function
def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Addition(Value1, Value2)
    print("Addition is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()