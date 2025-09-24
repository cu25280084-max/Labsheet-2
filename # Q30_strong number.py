# Q30_strong number
# Check if a number is strong (sum of factorial of digits equals the number)

num = int(input("Enter a number: "))
ori = num              # Store original number for comparison
sum_of_factorials = 0

# Q30_process digits
while num > 0:
    digit = num % 10            # Extract last digit
    
    factorial = 1
    for i in range(1, digit + 1):  
        factorial *= i          # Calculate factorial of digit
    
    sum_of_factorials += factorial
    num = num // 10             # Remove last digit

# Q30_check strong
if sum_of_factorials == ori:
    print("Yes, it is a Strong number")
else:
    print("No, it is not a Strong number")
