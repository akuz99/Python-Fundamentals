from math import floor

def longest_line(x1, y1, x2, y2, x3, y3, x4, y4: float) -> str:
     line1 = (x1 - x2)**2 + (y1 - y2)**2
     line2 = (x3 - x4)**2 + (y3 - y4)**2

     if line1 >= line2:
         p1 = (x1, y1)
         p2 = (x2, y2)

     else:
         p1 = (x3, y3)
         p2 = (x4, y4)

     if p1[0] ** 2 + p1[1] ** 2 > p2[0] ** 2 + p2[1] ** 2:
         p1, p2 = p2, p1

     return f"({floor(p1[0])}, {floor(p1[1])})({floor(p2[0])}, {floor(p2[1])})"


first = float(input())
second = float(input())
third = float(input())
fourth = float(input())
fifth = float(input())
sixth = float(input())
seventh = float(input())
eighth = float(input())

print(longest_line(first, second, third, fourth, fifth, sixth, seventh, eighth))
