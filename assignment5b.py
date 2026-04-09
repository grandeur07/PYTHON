# functions with parameters
def greet(name):
    print("Hi", name)

greet("Grandeur")
greet("Tourist")

# Additional functions with parameters
def add(num1, num2):
    ans = num1 + num2
    print("The addition is", ans)

add(10,20)
add(37,23)
add(18,56)

# subtracion functions with parameters
def sub(num1,num2):
    ans=num1-num2
    print("The subtraction is", ans)
sub(50,30)
sub(10,5)
sub(45,20)


# Area of a circle with paranmeters
pi=3.142
def area_circle(radius):
    ans=pi*radius**2
    print("The area of the circle is", ans)
area_circle(7)
area_circle(14)
area_circle(28)

# Area of a trapezium
def area_trapezium(height,width_a,width_b):
    ans = 0.5*(width_a + width_b)*height
    print("The area of the trapezium is", ans)
area_trapezium(5,10,22)
area_trapezium(10,20,22)
area_trapezium(7,220,210)
