#Write a lambda function which accepts one number and returns square of that number.

Square = lambda No : No * No

#print("Square is : ",Square(5))

def main():
    Num = int(input("Enter Number : "))
    print("Square of ",Num," is : ",Square(Num))

if __name__ == "__main__":
    main()