def multiplication_sign(current_numbers: list) -> str:
    counter_negative = 0
    for number in current_numbers:
        if number == 0:
            print("zero")
            break

        elif number < 0:
            counter_negative += 1
    else:
        if counter_negative % 2 != 0:
            print("negative")
        else:
            print("positive")


numbers = [int(input()), int(input()), int(input())]

multiplication_sign(numbers)