# Q21_sum digits
# Find the sum of digits of a number.

A = int(input("Enter Number: "))
total = 0

# Q21_sum loop
while A > 0:
    # Get the last digit
    digit = A % 10      
    total = total + digit
    # Remove the last digit
    A = A // 10       

# Q21_output
print("Sum of digits:", total)
