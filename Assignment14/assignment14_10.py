# Write a lambda function which accepts three numbers and returns largest number.

# Lambda function: Lambda supports if-else, but not elif as a keyword.
Largest = lambda a, b, c: a if (a > b and a > c) else (b if (b > c and b > a) else c)

# Main function
def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))
    Value3 = int(input("Enter third number : "))

    Ans = Largest(Value1, Value2, Value3)
    print("Largest number is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()