train = [0] * int(input())

while True:
    command = input().split()
    if command[0] == "End":
        print(train)
        break

    current_command = command[0]

    if current_command == "add":
        train[-1] += int(command[1])
    elif current_command == "insert":
        wagon = int(command[1])
        people = int(command[2])
        train[wagon] += people
    elif current_command == "leave":
        wagon = int(command[1])
        people = int(command[2])
        train[wagon] -= people













# number_of_wagons = int(input())
#
# train = [0 for wagons in range(number_of_wagons)]
#
# command = input()
# while command != 'End':
#     parts = command.split()
#     if parts[0] == "add":
#         train[-1] += int(parts[1])
#
#     elif parts[0] == "insert":
#         train[int(parts[1])] += int(parts[2])
#
#     elif parts[0] == "leave":
#         train[int(parts[1])] -= int(parts[2])
#
#
#     command = input()
#
# print(train)