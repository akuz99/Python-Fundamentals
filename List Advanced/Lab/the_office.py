employees_happiness = list(map(int, input().split()))
factor = int(input())

multiplied_happiness = list(map(lambda x: x * factor, employees_happiness))

average_happiness = sum(multiplied_happiness) / len(employees_happiness)

happy_count = list(filter(lambda x: x >= average_happiness, multiplied_happiness))

if len(happy_count) >= len(employees_happiness) / 2:
    print(f"Score: {len(happy_count)}/{len(employees_happiness)}. Employees are happy!")
else:
    print(f"Score: {len(happy_count)}/{len(employees_happiness)}. Employees are not happy!")


