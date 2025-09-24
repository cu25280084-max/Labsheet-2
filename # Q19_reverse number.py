# Q19_reverse number
# Reverse a number using a loop

A = int(input("Enter Number: "))
B = A
rev = 0

# Q19_build reverse
while B>0:
    digit = B % 10
    rev = rev*10 + digit
    B = B // 10

# Q19_output
print("Reversed Number is: ", rev)
