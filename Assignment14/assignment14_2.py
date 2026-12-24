# Write a lambda function which accepts one number and returns cube of that number.

# Lambda function
Cube = lambda x : x ** 3

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = Cube(Value)
    print("Cube of the number is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()