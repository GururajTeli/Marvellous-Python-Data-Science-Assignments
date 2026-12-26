''' Write a lambda function using filter() which accepts a list of numbers 
and returns the count of even numbers. '''

from UserDefinedFMRModule import filterX

# Lambda function
ChkEven = lambda x : (x % 2 == 0)

# Main function
def main():
    Data = [1, 2, 3, 4, 5, 6]
    print(f"Input data : {Data}")

    FData = filterX(ChkEven, Data)
    print(f"Data after filter : {len(FData)}")

# Entry point of the program
if __name__ == "__main__":
    main()