# Program to calculate the perimeter of a rectangle
print("--- Rectangle Perimeter Calculator ---")

length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

perimeter = 2 * (length + width)

print(f"Length: {length}, Width: {width}")
print(f"Perimeter of the rectangle is: {perimeter:.2f}")
