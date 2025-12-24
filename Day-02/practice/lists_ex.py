 # List

a = [1,2.0,"hello",True]     # First way to write List    
print(type(a))
a.append(500)
print(a)

clouds = list ()             # Second way to write List   
print(type(clouds))
clouds.append("AWS")
clouds.append("GCP")
clouds.append("Azure")
clouds.append("Alibaba")
clouds.append("Oracle")
clouds.append("utho")
print(clouds)
print("Lenth of list is: ", len(clouds))
print("Worlds most popular cloud provider is: ", clouds[0])
print("Indian Cloud service provider is: ", clouds[-1])

print(dir(clouds))  # We get option what we do with lists Eg: append,count,add,copy
print(clouds.count.__doc__)  # we get detail info about count 


# [ AWS , GCP, Azure, Alibaba, Oracle, utho]
# range(5) -> 0,1,2,3,4



# iterate a List
for i in clouds:
    if i == "AWS":
        print(f"{i} Market Leader")  #op: AWS Market Leader
    elif i == "utho":
        print("Indian cloud")  #op: Indian cloud
    else:
        print("Company own cloud")
      

