#26_pyramid_pattern
n = 5  # Number of rows

for i in range(1, n + 1):
    # Print spaces
    print(" " * (n - i), end="")  
    
    # Print numbers from 1 to i
    for j in range(1, i + 1):
        print(j, end=" ")  
    
    # Move to next line
    print()
