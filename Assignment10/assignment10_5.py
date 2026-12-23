# 5. Write a program which accepts one number and prints all odd numbers till that number.

def DisplayOddNumbers(No):
    for num in range(1, No + 1, 2):
        print(num, end = " ")

# Main function
def main():
    Value = int(input("Enter the number : "))

    DisplayOddNumbers(Value) # Calling DisplayOddNumbers function

# Entry point of the program
if __name__ == "__main__":
    main()