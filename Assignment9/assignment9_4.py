# 4. Write a program which accepts one number and prints cube of that number.

def GetCube(No):
    return No ** 3

# Main function
def main():
    Value = int(input("Enter the number : "))

    Ans = GetCube(Value) # Calling GetCube function

    print("Cube of the number is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()