def factorial_division(number: int) -> int:
    for current_number in range(number -1, 1, -1):
         number *=current_number
    return number


first_number = int(input())
second_number = int(input())
first_result = factorial_division(first_number)
second_result = factorial_division(second_number)
result = first_result / second_result

print(f"{result:.2f}")