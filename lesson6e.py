# Exception handling
marks = 80

try:
    divide = marks / 2
    print(divide)
except Exception as e:
    print("Exception caught", e)
else:
    print("The code works nicely")
finally:
     print("This is shown regardless of what happens")
