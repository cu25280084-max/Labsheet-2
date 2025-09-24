# Q18_fibonacci
# Print Fibonacci series up to n terms

n = int(input("Enter the value of n: "))
first = 0
second = 1

# Q18_print first terms
if n >= 1:
    print(first)   # Print 0
if n >= 2:
    print(second)  # Print 1

# Q18_generate rest
for i in range(3, n + 1):
    var = first + second        # Sum of previous two terms
    print(var)                  # Print current term
    first = second              # Update first
    second = var                # Update second
