#Write a lambda function which accepts two numbers and returns minimum number.

Comapre = lambda A,B : A < B

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Result = Comapre(No1,No2)

    if(Result == True):
        print(No1, " is minimum number than ",No2)
    else:
        print(No2, " is minimum number than ",No1)

if __name__ == "__main__":
    main()