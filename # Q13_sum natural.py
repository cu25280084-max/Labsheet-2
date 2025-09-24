# Q13_sum natural
# Print the sum of first n natural numbers.

# Q13_input
A=int(input("Enter your number: "))

# Q13_initialize
sum=0

# Q13_loop
for i in range(1,A+1):
    # Q13_accumulate
    sum+=i

# Q13_output
print("Sum of n natural number: ",sum)
