#Write a lambda function which accepts one number and return cube of that number.

Cube = lambda No : No * No * No

def main():
    Num = int(input("Enter number : "))
    print("Cube of ",Num," is : ", Cube(Num))

if __name__ == "__main__":
    main()