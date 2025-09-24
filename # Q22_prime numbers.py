# Q22_prime numbers
# Print all prime numbers between 1 and 100

for num in range(2, 101):      # Check each number from 2 to 100
    is_prime = True             # Assume num is prime
    for i in range(2, num):    # Test divisibility by numbers less than num
        if num % i == 0:       # If divisible, it's not prime
            is_prime = False
            break               # Exit inner loop early
    if is_prime:
        print(num)              # Print prime number
