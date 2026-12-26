''' Write a lambda function using reduce() which accepts a list of numbers 
and returns the minimum element. '''

from functools import reduce

# Lambda function
Minimum = lambda x, y : x if (x < y) else y

# Main function
def main():
    Data = [4, 3, 5, 1, 2]
    print(f"Input data : {Data}")

    RData = reduce(Minimum, Data)
    print(f"Data after reduce : {RData}")

# Entry point of the program
if __name__ == "__main__":
    main()