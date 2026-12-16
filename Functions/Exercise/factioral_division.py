def factorial_division(first, second: int) -> int:
    factorial_sum_first = 1
    factorial_sum_second = 1
    for digit in range(first, 1, -1):
         factorial_sum_first *= digit


    for digit in range(second, 1, -1):
        factorial_sum_second *= digit

    return factorial_sum_first / factorial_sum_second


first_number = int(input())
second_number = int(input())
result = factorial_division(first_number, second_number)

print(f"{result:.2f}")