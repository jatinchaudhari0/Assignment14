#Write a lambda function which accepts two numbers and returns maximum number.

Compare = lambda A,B : A > B

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Result = Compare(No1,No2)
    if(Result == True):
        print(No1, " is maximum number than ", No2)
        return
    else:
        print(No2, " is maximum number than ", No1)

if __name__ == "__main__":
    main()