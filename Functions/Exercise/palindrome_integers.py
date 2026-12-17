def is_palindrome(current_number: str) -> bool:
    return current_number == current_number[::-1]



numbers = input().split(", ")
for number in numbers:
    print(is_palindrome(number))


# def is_palindrome(list_of_numbers: list) -> None:
#     for number in list_of_numbers:
#         if number == number[::-1]:
#             print(True)
#         else:
#             print(False)
#
#
# numbers = input().split(", ")
# is_palindrome(numbers)


