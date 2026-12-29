# Program to calculate the perimeter of a circle
import math

print("--- Circle Perimeter Calculator ---")
radius = float(input("Enter the radius of the circle: "))

perimeter = 2 * math.pi * radius

print(f"Radius: {radius}")
print(f"Perimeter of the circle is: {perimeter:.2f}")
