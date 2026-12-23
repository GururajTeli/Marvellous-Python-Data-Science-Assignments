''' 1. Write a program which accepts one character and checks whether it is vowel or consonant.

Input: a
Output: Vowel '''

def ChkVowel(Str1):
    Vowel_List = ["a", "e", "i", "o", "u"]

    return (Str1.lower() in Vowel_List)

# Main function
def main():
    Value = input("Enter the character : ")

    Ans = ChkVowel(Value) # Calling ChkVowel function

    if (Ans == True):
        print("Vowel")
    else:
        print("Consonant")

# Entry point of the program
if __name__ == "__main__":
    main()