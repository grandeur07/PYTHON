# nested IF statements
age = 10
weight = 56

if age < 15:
    if weight > 50:
        print("You can donate")
    else: 
        print("You cannot donate")
else:
    print("You cannot donate")

# Another IF programme
x = 41
if x >10:
    print("X above 10")
    if x >20:
        print("X also above 20")
    else:
        print("But not above 20")

# Three leverls of nesting
score = 85
attendance = 70
submitted = False

if score >= 60: 
    if attendance >= 80:
        if submitted:
            print("Pass with good standing")
        else:
            print("pass but missing assignment")
    else:
        print("pass but with low attendance")
else:
    print("fail")