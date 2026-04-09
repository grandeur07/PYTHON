# if - else
number = 10

if number < 0:
    print("This is a negative number")
else:
    print("This is a positive number")

# Comparison opreator
# greater than or equal to
if number >= 10:
    print("The number is equal or greater than 10")
else:
    print("The number is less than 10")

# Less than or equal to
if number <= 9:
    print("This number is less than or equal to 9")
else:
    print("This number is graeater than 9")

# Equal to
if number == 9:
    print("The number is 9")
else:
    print("The number is not 9")


# Logical operators
# Logical AND
num1 = 10
num2 = 20
if number >= num1 and num2 <= number:
    print("Both num 1 and num2 return true compaired to number")
else:
    print("either num1 or num2 is false")

# Logical OR
if num1 <= number or num2 >= number:
    print("Both num1 and num2 return true compaired to number")
else:
    print("None between num1 and num2 either return true")

# Logical NOT
if not(num1 > 0):
    print("num1 is not greater than 0")
else:
    print("num1 is greater than 0")