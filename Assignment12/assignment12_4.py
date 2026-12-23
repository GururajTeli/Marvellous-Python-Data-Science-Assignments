''' 4. Write a program which accepts one number and prints that many numbers starting from 1.

Input: 5
Output: 1 2 3 4 5 '''

def DisplayNumbers(No):
    for i in range(1, No + 1, 1):
        print(i, end = " ")

# Main function
def main():
    Value = int(input("Enter the number : "))

    DisplayNumbers(Value) # Calling DisplayNumbers function

# Entry point of the program
if __name__ == "__main__":
    main()