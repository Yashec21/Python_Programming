def reversNumber(no):
    revers = 0

    while(no != 0):
        iDigit = no % 10
        revers = iDigit + (revers * 10)
        no = int(no / 10)

    return revers

def main():
    no = int(input("Enter the number : "))

    revers = reversNumber(no)
    print("Revers number is : ",revers)

if __name__ == "__main__":
    main()