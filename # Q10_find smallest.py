# Q10_find smallest
# Find the smallest among three numbers.

# Q10_input numbers
First=int(input("Enter First Number: "))
Second=int(input("Enter Second  Number: "))
Third=int(input("Enter Third  Number: "))

# Q10_check first
if First<Second and First<Third:
    print("First number is smallest among three numbers. ",First)

# Q10_check second
elif Second<First and Second<Third:
    print("Second number is smallest among three numbers. ",Second)

# Q10_check third
elif Third<First and Third<Second:
    print("Third number is smallest among three numbers. ", Third)

# Q10_handle others
else:
    print("All your enterd numbers are zero OR duplicat values")
