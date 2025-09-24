# Q4_display grade
# Display a grade based on marks.

marks = int(input("Enter your marks: "))

# Q4_check A grade
if marks in range(90,101):
    print("A grade")

# Q4_check B grade
elif marks in range(75,90):
    print("B grade")

# Q4_check C grade
elif marks in range(50,75):
    print("C grade")

# Q4_check F grade
else:
    print("F")
