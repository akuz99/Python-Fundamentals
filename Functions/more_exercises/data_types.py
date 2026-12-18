def data_action(command: str) -> str | int | float:
    value = input()
    if command == "int":
        return int(value) * 2
    elif command == "real":
        return f"{float(value) * 1.5:.2f}"
    else:
        return f"${value}$"


data_type = input()
print(data_action(data_type))



