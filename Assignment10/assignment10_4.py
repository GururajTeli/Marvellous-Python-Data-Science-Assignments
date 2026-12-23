''' 4. Write a program which accepts one number and prints all even numbers till that number.

Input: 10
Output: 2 4 6 8 10
'''

def DisplayEvenNumbers(No):
    for num in range(2, No + 1, 2):
        print(num, end = " ")

# Main function
def main():
    Value = int(input("Enter the number : "))

    DisplayEvenNumbers(Value) # Calling DisplayEvenNumbers function

# Entry point of the program
if __name__ == "__main__":
    main()