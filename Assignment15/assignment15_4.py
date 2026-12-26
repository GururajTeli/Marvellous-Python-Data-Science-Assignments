''' Write a lambda function using reduce() which accepts a list of numbers 
and returns the addition of all elements. '''

from UserDefinedFMRModule import reduceX

# Lambda function
Addition = lambda x, y : x + y

# Main function
def main():
    Data = [1, 2, 3, 4, 5, 6]
    print(f"Input data : {Data}")

    RData = reduceX(Addition, Data)
    print(f"Data after reduce : {RData}")

# Entry point of the program
if __name__ == "__main__":
    main()