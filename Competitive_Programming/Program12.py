def CountDigits(no):

    count = 0
    
    while(no != 0):
        iDigit = no % 10
        count = count + 1
        no = int(no / 10)

    return count
    

def main():
    no = int(input("Enter the number : "))

    count = CountDigits(no)

    print("Number of digit is : ",count)

if __name__ == "__main__":
    main()