"""Exercise 4 """


def is_in_list(ordered_list, target):
    return target in ordered_list


if __name__ == "__main__":
    ordered = []

    for i in range(6):
        num = int(input(f"Enter number {i + 1}: "))
        ordered.append(num)

    for x in [5, 10, 15, 20, 25]:
        print(f"{x} in list? Boolean: {is_in_list(ordered, x)}")
