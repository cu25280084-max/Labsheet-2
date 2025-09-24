# Q29_find LCM
# Find the LCM of two numbers using a loop

A = int(input("Enter 1st number: "))
B = int(input("Enter 2nd number: "))

i = max(A, B)  # Start checking from the larger number

# Q29_loop find LCM
while True:
    if i % A == 0 and i % B == 0:  # If divisible by both numbers
        LCM = i                   # Found LCM
        break
    i += 1                        # Increment to check next number

# Q29_output
print("LCM of", A, "and", B, "is:", LCM)
