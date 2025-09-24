# Q7_triangle type
# Determine the type of a triangle based on angles.

# Q7_input angles
print("• Enter angles of the triangle,\n• Sum of all angles must be 180")
First=int(input("Enter First angle of the trinagle: "))
Second=int(input("Enter Second angle of the trinagle: "))
Third=int(input("Enter Third angle of the trinagle: "))

# Q7_check equilateral
if First==Second==Third:
    print("These angles will form a equilateral triangle")

# Q7_check isosceles
elif First==Second and Second!=Third or First==Third and Third!=Second or Third==Second and Second!=First:
    print("These angles will form a Isosceles triangle ")

# Q7_check scalene
elif First!=Second and Second!=Third and Third!=First:
    print("These angles will form a scalene triangle ")
