# 4. Write a program which accepts one number and prints binary equivalent.

# Using divide by 2

def GetBinary(No):
    Binary_Lst = []

    while No > 0:
        Rem = No % 2
        Binary_Lst.append(str(Rem))
        No = No // 2

    Binary_Lst.reverse()

    # Join all the binary digits stored in the list into a single string 
    # and convert that string into an integer
    return int("".join(Binary_Lst))

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = GetBinary(Value) # Calling GetBinary function
    print("The binary is : ", Ans)
    
# Entry point of the program
if __name__ == "__main__":
    main()