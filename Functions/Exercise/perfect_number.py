def perfect_number(current_number: int) -> None:
    perfect_sum = 0

    for digit in range(1, current_number):
        if current_number % digit == 0:
            perfect_sum += digit

    if perfect_sum == current_number:
        print("We have a perfect number!")

    else:
        print("It's not so perfect.")


number = int(input())
perfect_number(number)