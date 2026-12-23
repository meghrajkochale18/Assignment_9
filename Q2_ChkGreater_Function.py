def ChkGreater(No1, No2):
    if (No1 > No2):
        print(No1, "is greater.")
    elif (No2 > No1):
        print(No2, "is greater.")
    else:
        print("Both numbers are equal.")


def main():
    value1 = int(input("Enter the first number : "))
    value2 = int(input("Enter the second number : "))

    print("Inputs are :", value1, ",", value2)
    Ans = ChkGreater(value1, value2)


if __name__ == "__main__":
    main()