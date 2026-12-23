def division(No):

    if ( (No % 3) == 0) and ( (No % 5) == 0) :
        print("The number is divisible by 3 and 5.")
    else:
        print("The number is not divisible by 3 and 5.")
    
def main():
    value = int(input("Enter a number : "))

    division(value)

if __name__ == "__main__" :
    main()