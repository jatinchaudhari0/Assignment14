#Write a lambda function which accepts one number and returns True if number is divisible by 5.

CheckDiv = lambda No : (No % 5 == 0)

def main():
    Num = int(input("Enter number : "))

    Result = CheckDiv(Num)

    if(Result == True ):
        print(Num, " is divisible by 5.")
    else:
        print(Num, " is not divisible by 5.")

if __name__ == "__main__":
    main()