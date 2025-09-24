# Q17_find factorial
# Find the factorial of a given number.

# Q17_input
A=int(input("Enter number: "))

# Q17_initialize
fact=1
i=1

# Q17_loop
while i<=A:
    # Q17_multiply
    fact*=i
    # Q17_increment
    i+=1

# Q17_output
print(fact)
