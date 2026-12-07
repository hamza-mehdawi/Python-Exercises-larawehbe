"""Exercise 2 - Even and odd."""


def exercise_2():
    n = int(input("Enter a number: "))

    if n % 2 == 0:
        print(f"{n} is even")
    else:
        print(f"{n} is odd")

    if n % 4 == 0:
        print(f"{n} is a multiple of 4")

    num = int(input("Enter a number to check : "))
    check = int(input(f"Enter a number to divide by {num}: "))

    # Handle zero before dividing
    if check == 0:
        print("Cannot divide by zero")
    else:
        print(f"{check} divides {num} evenly" if num % check == 0 else f"{check} does not divide {num} evenly")


if __name__ == "__main__":
    exercise_2()