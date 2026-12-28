def CheckGrater(no1, no2):
    if(no1 < no2):
        return no2
    elif(no1 == no2):
        return no1
    else:
        return no1

def main():
    print("Enter first number :")
    No1 = int(input())

    print("Enter second number :")
    No2 = int(input())

    Ans = CheckGrater(No1,No2)

    print("Grater number is : ",Ans)

if __name__ == "__main__":
    main()