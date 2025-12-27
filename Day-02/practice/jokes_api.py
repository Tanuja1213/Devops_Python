import requests

jokes_api = "https://official-joke-api.appspot.com/random_joke"


def get_joke():

    joke = requests.get(url=jokes_api)
    final_joke = joke.json()["setup"] + joke.json()["punchline"]
    return final_joke  # we can also return the value , insted of print
    
   

final_joke= get_joke()  # if we retuen the value we need to catch the value
print(final_joke) 