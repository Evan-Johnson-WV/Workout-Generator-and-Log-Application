import time 
import requests

header = {"X-Api-Key": "mFk53s3Do+2vrxRlpoK40Q==k5ytpTzrAizs2VXv"}
done = False
while done is False:
    file = open('help.txt', 'r')
    text = file.read()
    if len(text) < 50 and len(text) != 0:
        url = f'https://api.api-ninjas.com/v1/exercises?name={text}'
        response = requests.get(url, headers=header)
        instructions = response.json()[0]["instructions"]
        file = open('help.txt', 'w')
        file.write(instructions)
    time.sleep(2)