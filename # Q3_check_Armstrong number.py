# Q3_check_Armstrong number
Ori = int(input("Enter Your Number: "))
A1 = Ori  # Copy of original number for counting digits
A2 = Ori  # Copy of original number for sum calculation
B = 0     # To store number of digits
var = 0   # To store sum of digits^B

# Count number of digits
while A1 > 0:
    digit = A1 % 10
    A1 = A1 // 10
    B += 1

# Calculate sum of digits^B
while A2 > 0:
    digit = A2 % 10
    var += digit ** B
    A2 = A2 // 10

# Check if number is Armstrong
if Ori == var:
    print("Yes, your number is an Armstrong number.")
else:
    print("No, your number is NOT an Armstrong number ")
