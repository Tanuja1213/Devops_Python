# Get env from user and print it

env = input("Enter Environmanet:") #taking i/p from user from keyboard
    
print(" the user input env are" ,env)

if env=="prd":
    print("do not deply")
elif env=="stg":
    print("take backup")
else:
    print("safe to deploy")

a= int(input("enter a"))
b= int(input ("enter b"))

print (" addition is ", a+b)








# get Env from user and print

env=input("Enter the Environmanet")

print(env)