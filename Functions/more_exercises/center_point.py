from math import floor
def closest_point(x1, y1, x2, y2: float) -> str:
    first_point = (x1**2 + y1**2)
    second_point = (x2**2 + y2**2)
    if first_point < second_point:
        return f"{floor(x1),floor(y1)}"
    elif second_point < first_point:
        return f"{floor(x2),floor(y2)}"
    else:
        return f"{floor(x1),floor(y1)}"


first = float(input())
second = float(input())
third = float(input())
fourth = float(input())

print(closest_point(first, second, third, fourth))