# Q6_triangle validity
# Check whether a triangle is valid given its angles.

# Q6_input angles
First=int(input("Enter First angle of the trinagle: "))
Second=int(input("Enter Second angle of the trinagle: "))
Third=int(input("Enter Third angle of the trinagle: "))

# Q6_calculate sum
Sum=First+Second+Third

# Q6_check invalid
if First<=0 or Second<=0 or Third<=0:
    print("Invald angles")
else:
    # Q6_check triangle
    print("Valid angles")
    if Sum != 180:
        print("Given angles will not form a triangle")
    else:
        print("Given angles will form a triangle")
