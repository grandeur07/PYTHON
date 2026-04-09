def greet():
    print("Hi")

greet()


# 2nd function
def add():
    num1 = 10
    num2 = 20
    ans = num1 + num2
    print("The addition is", ans)

add()

def subtraction():
    num1 = 10
    num2 = 20
    ans = num2 - num1
    print("The subtraction is", ans)
subtraction()

# create a function to find the area of a circle (radius=7)
def area_cirlce():
    radius=7
    pi=3.142
    area_cirlce = pi*radius**2
    print("The area of the circle is", area_cirlce)
area_cirlce()

# area of a trapezium
def area_trapezium():
    height = 5
    width_a = 10
    width_b = 22
    area_trapezium = 0.5*(width_a+width_b)*height
    print("The area of the trapezium is",area_trapezium)
area_trapezium()
