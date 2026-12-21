# current_version = [int(digit) for digit in input().split(".")]
#
# current_version[-1] += 1
#
# for index in range(len(current_version) -1, -1, -1):
#     if current_version[index] > 9:
#         current_version[index] = 0
#         current_version[index - 1] += 1
#
# print(".".join(map(str, current_version)))
#
#

# current_version = int(input().replace(".", ""))
#
# next_version = current_version + 1
#
# print(str(next_version).replace("", ".").strip("."))
#
#

current_version = input().replace(".", "")

next_version = str(int(current_version) + 1)

print(".".join(next_version))