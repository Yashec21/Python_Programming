def CheckPalindrom(no):
    revers = 0

    while(no != 0):
        iDigit = no % 10
        revers = iDigit + (revers * 10)
        no = int(no / 10)

    return revers

def main():
    no = int(input("Enter the number : "))
    Ans = no

    revers = CheckPalindrom(no)

    if (Ans == revers):
        print("Number is palindrom")
    else:
        print("Number is not palindrom")

if __name__ == "__main__":
    main()