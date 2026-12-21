some_text = input().split()

print("\n".join([evens for evens in some_text if len(evens) % 2 == 0]))