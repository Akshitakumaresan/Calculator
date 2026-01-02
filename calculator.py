def main():
    x = int(input("What's x? "))
    y = int(input("What's y? "))
    operation = input("What operation to carry out? (enter +, *, - or /) ")

    if operation == "*":
        print(f"x times y is {x * y}")
    elif operation == "+":
        print(f"x add y is {x + y}")
    elif operation == "-":
        print(f"x take away y is {x - y}")
    elif operation == "/":
        if y == 0:
            print("Cannot divide by zero.")
        else:
            print(f"x divided by y is {x / y}")
    else:
        print("INVALID OPERATION")
main()
