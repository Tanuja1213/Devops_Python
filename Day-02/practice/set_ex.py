info = {}   # empty Dict
days = set () # empty set
days = {"Sunday", "Monday", "Sunday", "Monday"}
print(days)
print(type(info))

# remove duplicate number from list
num = [1,2,3,4,5,6,6,7,7,4,2,1,-1,0.1]

num = set(num)  # convert list to set
print(num)

print(type(num))

num = list(set(num))  # convert set to list
print(num)
print(type(num))