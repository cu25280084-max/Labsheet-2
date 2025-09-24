# Q28_find HCF
# Find the HCF of two numbers using a loop

A = int(input("Enter 1st number: "))
B = int(input("Enter 2nd number: "))

hcf = 1  # Initialize HCF

# Q28_loop check
for i in range(1, min(A, B) + 1):
    if A % i == 0 and B % i == 0:  # If i divides both numbers
        hcf = i                    # Update HCF

# Q28_output
print("HCF of", A, "and", B, "is: ", hcf)

