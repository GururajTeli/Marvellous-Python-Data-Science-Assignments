''' Write a lambda function using filter() which accepts a list of strings 
and returns a list of strings having length greater than 5. '''

from UserDefinedFMRModule import filterX

# Lambda function
ChkStringLength = lambda x : (len(x) > 5)

# Main function
def main():
    Data = ["apple", "banana", "pineapple", "jackfruit", "mango", "grapes"]
    print(f"Input Data : {Data}")

    FData = filterX(ChkStringLength, Data)
    print(f"Data after filter : {FData}")

# Entry point of the program
if __name__ == "__main__":
    main()