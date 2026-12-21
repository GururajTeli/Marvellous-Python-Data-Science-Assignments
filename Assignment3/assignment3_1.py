# A function created by a programmer using the def keyword is called a user-defined function.
# Write a function to accept two numbers and return their multiplication.

def Multiplication(No1, No2):
    Result = 0
    Result = No1 * No2
    return Result

def main():
    Val1 = int(input("Enter first number : "))
    Val2 = int(input("Enter second number : "))

    Ans = Multiplication(Val1, Val2)
    print("Multiplication is : ", Ans)

if __name__ == "__main__":
    main()
