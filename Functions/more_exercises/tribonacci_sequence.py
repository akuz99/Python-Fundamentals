def tribonacci_sequence(current_number: int) -> None:
    a = 1
    b = 1
    c = 2
    for _ in range(current_number):
        print(a, end=" ")
        next_number = a + b + c
        a, b, c = b, c, next_number

    return None




number = int(input())
tribonacci_sequence(number)