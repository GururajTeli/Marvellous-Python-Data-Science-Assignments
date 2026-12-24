# 2. Write a program which accepts radius of circle and prints area of circle.

def DisplayCircleArea(Radius, PI = 3.14):
    Area = 0
    Area = PI * (Radius * Radius)
    return Area

# Main function
def main():
    Value = int(input("Enter the radius : "))

    Ans = DisplayCircleArea(Value) # Calling DisplayCircleArea function
    print("Area of circle is : ", Ans)

# Entry point of the program
if __name__ == "__main__":
    main()