# Q20_count digits
# Count the number of digits in a number.

A = int(input("Enter Number: "))
count = 0

# Q20_count loop
while A > 0:
    A = A // 10
    count += 1

# Q20_output
print(count)
