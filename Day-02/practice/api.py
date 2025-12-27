import requests

api_url = "https://jsonplaceholder.typicode.com/todos/1" # server URL (API)

response= requests.get(url=api_url)

print(response)

#   print(dir(requests))  # get a list what we do with requests 


print(response.json())  # get URL data in output

for key,value in response.json().items():
    if key == "userId":
        if value in [1,2,3,4]:
            print("User Found")