def main():
    no = int(input("Enter the number : "))

    Ans = 1
    for i in range(1,no+1,1):
        Ans = Ans * i

    print("Factorial of that number is : ",Ans)

if __name__ == "__main__":
    main()