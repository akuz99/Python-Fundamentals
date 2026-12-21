to_do_list = [0] * 10

while True:
    command = input()
    if command == "End":
        break

    importance, note = command.split("-")
    importance = int(importance) - 1

    to_do_list.pop(importance)
    to_do_list.insert(importance, note)


to_do_list = list(filter(None, to_do_list))
print(to_do_list)
