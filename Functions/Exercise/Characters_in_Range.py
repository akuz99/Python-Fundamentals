def characters_in_range(first: str, second: str) -> list:
    ascii_characters = []
    for ascii_code in range(ord(first) + 1, ord(second)):
        ascii_characters.append(chr(ascii_code))

    return ascii_characters


first_char = input()
second_char = input()

final_result = characters_in_range(first_char, second_char)
print(" ".join(final_result))


#
# def characters_in_range(first: int, second: int) -> str:
#     result = ""
#     for ascii_code in range(first + 1, second):
#         result += chr(ascii_code) + " "
#     return result
#
#
#
# first_char = input()
# second_char = input()
#
#
# final_result = characters_in_range(ord(first_char), ord(second_char))
# print(final_result.rstrip())

