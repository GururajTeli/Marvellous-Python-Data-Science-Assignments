''' 3. Write a program which accepts one number and checks whether it is perfect number or not.
A perfect number is a positive whole number that equals the sum of its divisors (factors),
not counting the number itself.

Input: 6
Output: Perfect Number '''

def ChkPerfect(No):
    Sum = 0

    for i in range(1, No, 1):
        if (No % i == 0):
            Sum = Sum + i

    return (Sum == No)

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = ChkPerfect(Value) # Calling ChkPerfect function

    if (Ans == True):
        print("Perfect Number")
    else:
        print("Not a perfect number")

# Entry point of the program
if __name__ == "__main__":
    main()
