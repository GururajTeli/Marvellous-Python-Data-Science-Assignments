''' Write a lambda function using filter() which accepts a list of numbers 
and returns a list of numbers divisible by both 3 and 5. '''

from UserDefinedFMRModule import filterX

# Lambda function
ChkNumberDivisible = lambda x : (x % 3 == 0) and (x % 5 == 0)

# Main function
def main():
    Data = [5, 10, 15, 20, 30, 45]
    print(f"Input data : {Data}")

    FData = filterX(ChkNumberDivisible, Data)
    print(f"Data after filter : {FData}")

# Entry point of the program
if __name__ == "__main__":
    main()