import random

computer = random.randint(1,20)
print("Only 3 Attempts ")
try:
    attempt = 4
    for i in range(1,attempt):
        user = int(input(f"Attempt No {i} Enter No : "))

        if computer == user:
            print("!!! computer no and user choice no both are same")
            print("--------User win--------")
            break

        elif computer > user:
            print("user choice is low")
            print("-----------")

        else:
            print("user choice is high")
            print("-----------")

    else:
        print(f"Computer Choice No is {computer}")
        print("-------------Computer Win------------")

except ValueError:
    print("input only no")


