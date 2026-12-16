def even_odd_sum(number: str) -> str:
    sum_evens = 0
    sum_ods = 0

    for digit in number:
        digit = int(digit)

        if digit % 2 == 0:
            sum_evens += digit
        else:
            sum_ods += digit

    return sum_evens, sum_ods



number = input()
result_evens, result_odds = even_odd_sum(number)
print(f"Odd sum = {result_odds}, Even sum = {result_evens}")



# def even_odd_sum(number: str) -> str:
#     sum_evens = 0
#     sum_ods = 0
#
#     for i in range(len(number)):
#         digit = int(number[i])
#
#         if digit % 2 == 0:
#             sum_evens += int(number[i])
#         elif digit % 2 != 0:
#             sum_ods += int(number[i])
#
#     return sum_evens, sum_ods
#
#
#
# number = input()
# result_evens, result_odds = even_odd_sum(number)
# print(f"Odd sum = {result_odds}, Even sum = {result_evens}")
