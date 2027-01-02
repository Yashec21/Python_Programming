def Prime(no):
    if(no < 0):
        return

    for i in range(2, int(no/2), 1):
        if(no % i == 0):
            print("It is not prime number")
            return

    print("It is prime number")

def main():
    no = int(input("Enter the number : "))

    Prime(no)

if __name__ == "__main__":
    main()