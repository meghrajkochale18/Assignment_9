def square(No):
    return No * No
    
def main():
    value = int(input("Enter a number : "))

    Ans = square(value)
    print("Square of the number is :", Ans)

if __name__ == "__main__" :
    main()