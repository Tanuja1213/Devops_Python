import requests
import json

# Public API URL
api_url = "https://jsonplaceholder.typicode.com/users"

# Call the API
response = requests.get(api_url)

# Convert response to JSON
users = response.json()

# Process data (extract meaningful info)
processed_users = []

for user in users:
    user_info = {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "city": user["address"]["city"]
    }
    processed_users.append(user_info)

# Print processed output
print("Processed User Data:\n")
for user in processed_users:
    print(user)

# Save data to JSON file
with open("users_data.json", "w") as file:
    json.dump(processed_users, file, indent=4)

print("\nData saved to users_data.json")

