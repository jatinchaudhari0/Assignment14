#Write a lambda function which accepts two numbers and returns Muliplication.

Multi = lambda A,B : A * B

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    print("Multiplication of ",No1," and ",No2, " is : ",Multi(No1,No2))

if __name__ == "__main__":
    main()