def add(first: int, second: int) -> int:
    return first + second

def subtract(first: int, second: int) -> int:
    return first - second

def add_and_subtract(first: int, second: int, third: int) -> int:
    result_add = add(first, second)
    result_subtract = subtract(result_add, third)
    return result_subtract

first_num = int(input())
second_num = int(input())
third_num = int(input())

final_result = add_and_subtract(first_num, second_num, third_num)
print(final_result)