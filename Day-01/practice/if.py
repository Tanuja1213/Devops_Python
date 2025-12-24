# Take a number from the user.
# If the number is greater than 0, print "Positive number".

num= int(input("Enter Number"))
if num > 0:
    print("Positive number")

# If marks are 40 or more, print "Pass" Else, print "Fail"

mark= int(input("Enter your Marks:-"))
if mark >=40:
    print("Pass")
else :
    print("Fail")

# Take a color as input: "red" → "Stop" "yellow" → "Wait" "green" → "Go" Any other input → "Invalid color"

colour= input("Enter colour:-")

if colour == "red":
    print("Stop")
elif colour == "yellow":
    print("Wait")
elif colour == "green":
    print("Go")
else :
    print("Invalid colour")