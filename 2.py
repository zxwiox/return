def is_valid_triangle(side1, side2, side3):
    condition1 = side1 + side2 > side3
    condition2 = side2 + side3 > side1
    condition3 = side3 + side1 > side2
    return condition1 and condition2 and condition3
print(is_valid_triangle(2, 2, 2))
print(is_valid_triangle(2, 3, 10))
print(is_valid_triangle(3, 4, 5))