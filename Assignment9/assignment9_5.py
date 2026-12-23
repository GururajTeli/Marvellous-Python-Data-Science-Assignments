''' 5. Write a program which accepts one number and checks whether it is divisible by 3 and 5

Input: 15
Output: Divisible by 3 and 5
'''

def ChkDivisible(No):
    if((No % 3 == 0) and (No % 5 == 0)):
        return True
    else:
        False

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = ChkDivisible(Value) # Calling ChkDivisible function

    if(Ans == True):
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

# Entry point of the program
if __name__ == "__main__":
    main()