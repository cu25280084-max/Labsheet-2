# Q23_perfect number
# Check whether a number is perfect

A = int(input("Enter your Number: "))
Total = 0

# Q23_find divisors
for i in range(1, A):
    if A % i == 0:          # If i is a divisor of A
        Total += i          # Add it to the total

# Q23_check perfect
if A == Total:
    print("Yes, your number is Perfect number")
else:
    print("No, your number is NOT a Perfect number")
