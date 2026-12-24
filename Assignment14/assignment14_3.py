# Write a lambda function which accepts two numbers and returns maximum number.

# Lambda function
Max = lambda x, y : x > y

# Main function
def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Max(Value1, Value2)

    if (Ans == True):
        print("Maximum number is : ", Value1)
    else:
        print("Maximum number is : ", Value2)

# Entry point of the program
if __name__ == "__main__":
    main()