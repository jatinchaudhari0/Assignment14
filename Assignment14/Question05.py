#Write a lambda function which accepts one number and returns True if number is even otherwise False.

CheckEven = lambda No : (No % 2 == 0)

def main():
    Num = int(input("Enter number : "))
    Result = CheckEven(Num)

    if(Result == True):
        print(Num," is even number.")
    else:
        print(Num, " is not even number.")

if __name__ == "__main__":
    main()