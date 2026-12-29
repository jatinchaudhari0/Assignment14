#Write a lambda function which accepts one number and returns True if number is odd otherwise False.

CheckOdd = lambda No : (No % 2 != 0)

def main():
    Num = int(input("Enter number : "))

    Result = CheckOdd(Num)

    if(Result == True ):
        print(Num," is odd number.")
    else:
        print(Num," is not odd number.")

if __name__ == "__main__":
    main()