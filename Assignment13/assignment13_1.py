# 1. Write a program which accepts length and width of rectangle and prints area.

def DisplayArea(Length, Width):
    Area = 0
    Area = Length * Width
    return Area

# Main function
def main():
    Value1 = int(input("Enter the length : "))
    Value2 = int(input("Enter the width : "))

    Ans = DisplayArea(Value1, Value2) # Calling DisplayArea function
    print("Area of rectangle is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()