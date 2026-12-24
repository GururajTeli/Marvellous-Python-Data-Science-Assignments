# Write a lambda function which accepts two numbers and returns minimum number.

# Lambda function
Min = lambda x, y : x < y

# Main function
def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Min(Value1, Value2)

    if (Ans == True):
        print("Minimum number is : ", Value1)
    else:
        print("Minimum number is : ", Value2)

# Entry point of the program
if __name__ == "__main__":
    main()