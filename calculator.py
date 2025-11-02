try:
    first_no = int(input("Enter the No : "))
    second_no = int(input("Enter the No : "))
    op = input("Enter the operator like (+,-,*,/) : ")
except ValueError:
    print("Please Input the No")

try:
    if op == "+":
        print(f"Addition is {first_no} + {second_no} = ",first_no + second_no)
    elif op == "-":
        print(f"Subtraction is {first_no} - {second_no} = ",first_no - second_no)
    elif op == "*":
        print(f"Multiplication is {first_no} x {second_no} = ",first_no * second_no)
    elif op == "/":
        print(f"Division is {first_no} / {second_no} = ",first_no / second_no)
    else:
        print("!! invalid input")

except NameError:
    print("please input only no ")


