def Divisible(no):
    if((no % 3 == 0) and (no % 5 == 0)):
        print("Number is dividible by both numbers ")
    else:
        print(no,"Cant divisible by 3 & 5")

def main():
    no = int(input("Enter the number : "))

    Divisible(no)

if __name__ == "__main__":
    main()