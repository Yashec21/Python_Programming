def Cube(no):
    return no ** 3

def main():
    no = int(input("Enter the number : "))

    Ans = Cube(no)

    print("Cube is : ",Ans)

if __name__ == "__main__":
    main()