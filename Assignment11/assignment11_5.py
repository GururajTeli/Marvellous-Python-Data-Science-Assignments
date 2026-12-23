''' 5. Write a program which accepts one number and checks whether it is palindrome or not.

Input: 121
Output: Palindrome '''

def ChkPalindrome(No):
    Original_no = No
    Result = 0

    while (No > 0):
        Rem = No % 10
        Result = Result * 10 + Rem
        No = No // 10
        
    return (Result == Original_no)

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = ChkPalindrome(Value) # Calling ChkPalindrome function

    if (Ans == True):
        print("Palindrome")
    else:
        print("Not palindrome")


# Entry point of the program
if __name__ == "__main__":
    main()