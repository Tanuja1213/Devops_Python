import requests
import json 

api_url = "https://jsonplaceholder.typicode.com/users"

# Call API
response = requests.get(url=api_url)

# convert response into json
data = response.json()

# creates an empty list This list will store processed user data
process_data = []

for user in data:
    user_info = {
        "id":user["id"],
        "name":user["name"],
        "username":user["username"],
        "email":user["email"]
    }

# Adds user_info dictionary to the list processed_users

    process_data.append(user_info)

for user in process_data:
    print(user)  

# save data to Json File
# indent=4 tells Python: When you save JSON, add 4 spaces for each level so it looks neat and readable
# w = write
# json.dump() is used to save Python data into a JSON file
# file = because we save json as a file.

with open("output.json", "w") as file:
    json.dump(process_data, file , indent=4)

print("\nData Save to output.json")


      




#print(data)




