# Q25_reverse pattern
# Print a decreasing star pattern

rows = 5
for i in range(rows, 0, -1):   # Loop from 5 down to 1
    print("* " * i)            # Print i stars for current row
