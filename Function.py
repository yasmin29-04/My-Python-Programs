import math
#function to calculate the atea of a circle
def calculate_area(radius):
    area = math.pi*radius*radius
    return area
#read the radius from the user
radius = float(input("Enter the radius of the circle:"))
#calculate the area using the function
area = calculate_area(radius)
#Display the calculated area
print("The area of the circle is:",area)






























