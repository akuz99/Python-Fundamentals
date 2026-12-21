strings = input().split()
word = input()

palindrome = [string for string in strings if string == string[::-1]]
print(palindrome)

palindrome.count(word)
print(f"Found palindrome {palindrome.count(word)} times")

