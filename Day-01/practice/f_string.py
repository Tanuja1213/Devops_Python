# create a table 

num = int(input("Enter the number you want table for :- "))

for i in range (10):
    print (num*i)

numb = int(input("Enter the num:-"))

# string formating "f"
for i in range (1,11):
    print(f" {numb} x {i} = {numb*i}")

# Print name and city using f-string

name=input("Enter name:")
city=input("Enter city:")
print (f" Hello {name} , Welcome to {city}")