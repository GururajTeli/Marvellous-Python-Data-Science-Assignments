''' 1. Write a program which accepts one number and prints multiplication table of that number.

Input: 4
Output:
4 8 12 16 20 24 28 32 36 40 '''

def GetMultiplicationTable(No):
    for i in range(1, 11, 1):
        print(No * i, end =" ")

# Main function
def main():
    Value = int(input("Enter the number : "))

    GetMultiplicationTable(Value) # Calling GetMultiplicationTable function

# Entry point of the program
if __name__ == "__main__":
    main()