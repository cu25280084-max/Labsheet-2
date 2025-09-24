# Q2_check palindrome
# Check if a number is a palindrome.

A = int(input("Enter any Number: "))
B = A
rev = 0

# Q2_reverse number
while B>0:
    digit = B%10
    rev = rev*10 + digit
    B = B//10

# Q2_compare
if A == rev:
    print("Number is palindrome")
else:
    print("Number is not palindrome")
