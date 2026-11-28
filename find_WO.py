import requests

def find_workout():

    name = input("\nWhat was the type of the workout you are looking for? ")
    date = input("\nWhat was the date you preformed this workout? ")

    params = {
        "userId": name,
        "slot": date
    }
    
    url = "http://localhost:3000/load"

    response = requests.get(url, params=params)

    return print('\n', response.json()["progress"], '\n')
