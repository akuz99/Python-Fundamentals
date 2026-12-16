def sorted_numbers(numbers: list) -> list:
    return sorted(numbers)

numbers_as_string = input().split()
numbers_as_digits = []
for number in numbers_as_string:
    numbers_as_digits.append(int(number))

result = sorted_numbers(numbers_as_digits)
print(result)