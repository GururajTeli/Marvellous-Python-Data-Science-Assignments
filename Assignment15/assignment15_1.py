''' Write a lambda function using map() which accepts a list of numbers 
and returns a list of squares of each number. '''

from UserDefinedFMRModule import mapX

# Lambda function
GetSquare = lambda x : x * x

# Main function
def main():
    Data = [1, 2, 3, 4, 5, 6]
    print(f"Input data : {Data}")

    MData = mapX(GetSquare, Data)
    print(f"Data after map : {MData}")

# Entry point of the program
if __name__ == "__main__":
    main()