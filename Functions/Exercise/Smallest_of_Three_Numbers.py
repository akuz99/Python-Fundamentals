def find_smallest_number(list_of_numbers: list) -> int:
    return min(list_of_numbers)


first = int(input())
second = int(input())
third = int(input())

result = find_smallest_number([first, second, third])
print(result)