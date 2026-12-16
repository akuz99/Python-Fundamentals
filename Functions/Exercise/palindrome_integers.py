def is_palindrome(list_of_numbers: list) -> None:
    for number in list_of_numbers:
        if number == number[::-1]:
            print(True)
        else:
            print(False)


numbers = input().split(", ")
is_palindrome(numbers)


