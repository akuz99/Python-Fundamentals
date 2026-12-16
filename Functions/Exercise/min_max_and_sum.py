def min_max_sum(list_of_numbers: list) -> str:
    result = (f"The minimum number is {min(list_of_numbers)}\n"
             f"The maximum number is {max(list_of_numbers)}\n"
             f"The sum number is: {sum(list_of_numbers)}")
    return result



numbers = list(map(int, input().split()))
final_result = min_max_sum(numbers)

print(final_result)


