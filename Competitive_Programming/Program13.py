def SumDigits(no):

    sum = 0
    
    while(no != 0):
        iDigit = no % 10
        sum = iDigit + sum
        no = int(no / 10)

    return sum
    

def main():
    no = int(input("Enter the number : "))

    count = SumDigits(no)

    print("Sum of digit is : ",count)

if __name__ == "__main__":
    main()