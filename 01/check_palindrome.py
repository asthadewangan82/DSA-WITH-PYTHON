# palindrome number

n = 1234
temp = n
result = 0

while temp > 0:
    digit = temp % 10
    result = (result * 10) + digit
    temp = temp // 10

print("Reversed Number:", result)

if n == result:
    print("Palindrome")
else:
    print("Not Palindrome")