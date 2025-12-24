
info = {
    "name":"Tanuja", # str
    "Age":26, # int
    "girl":True, # bool
    "salary":15.5, # float
    "fav":["dance", 12, "travel", "mom", "dad"] # list
}


print("My name is ", info["name"]) #  get values from dictionary

print("My age is", info.get("ages")) # if we write wrong spelling it print None
print("my fav is", info.get("favs","Not Found")) # if we write wrong spelling it print Not Found


info.update ({"Birth":"Satara"})   #update data in Dict
print(info)

print(dir(info))  #iss Dir ke sath hum kya kr sakte hai usli list dikhegi

# iterate a Dict
for key,value in info.items():
    print(key,value)