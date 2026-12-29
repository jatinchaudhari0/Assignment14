#Write a lambda function which accepts two numbers and returns Addition.

Add = lambda A,B : A + B

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    print("Addition of ",No1," and ",No2, " is : ", Add(No1,No2))

if __name__ == "__main__":
    main()