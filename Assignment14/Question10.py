#Write a lambda function which accepts three numbers and returns largest number.

def Check(A,B,C):
    if(A > B) and (A > C):
        return A
    elif(B > C):
        return B
    else:
        return C

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    No3 = int(input("Enter third number : "))

    Result = Check(No1,No2,No3)

    print(Result," is greater number in ",No1," , ",No2, " and ", No3)

if __name__ == "__main__":
    main()