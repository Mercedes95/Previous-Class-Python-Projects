"""
Mercedes Belanger
Module 8 Programming Assignment
Part B File 3
This ptogram will calculate the hypotenuse length for a
right triangle, and the area and perimeter (sum of all
three side) given the lenth of sides A and B provided by
the user
"""
  # Input
sideA = float(input("Enter the length of side A: "))
sideB = float(input("Enter the length of side B: "))
  # Process
sideC = ((sideA**2) + (sideB**2)) ** 0.5
area = sideA * sideB * 0.5
perimeter = sideA + sideB + sideC;
  # Output
print("The length of the hypotenuse is...", end = '')  # The end = " " voids \n
print(format(sideC, '0.2f'))
print("The area is..." + format(area, '0.2f'))
print("The perimeter is..." + format(perimeter, '0.2f'))


