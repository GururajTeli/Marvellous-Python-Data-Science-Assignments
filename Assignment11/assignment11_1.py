''' 1. Write a program which accepts one number and checks whether it is prime or not.

Input: 11
Output: Prime Number '''

def ChkPrime(No):
    Cnt = 0

    if (No == 1):
        return False

    for i in range(2, No//2 + 1, 1):
        if (No % i == 0):
            Cnt = Cnt + 1

    return (Cnt == 0)


# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = ChkPrime(Value) # Calling ChkPrime function

    if (Ans == True):
        print("Prime number")
    else:
        print("Not a prime number")

# Entry point of the program
if __name__ == "__main__":
    main()