import time
import requests

header = {"X-Api-Key": "mFk53s3Do+2vrxRlpoK40Q==k5ytpTzrAizs2VXv"}
base_url = 'https://api.api-ninjas.com/v1/exercises?muscle='

done = False
rewrite = False
while done is False:
    file = open('create.txt', 'r')
    text = file.read()
    muscle = ''
    if text == '1':
        muscle = 'abdominals'
        rewrite = False
    elif text == '2':
        muscle = 'abductors'
        rewrite = False
    elif text == '3':
        muscle = 'adductors'
        rewrite = False
    elif text == '4':
        muscle = 'biceps'
        rewrite = False
    elif text == '5':
        muscle = 'calves'
        rewrite = False
    elif text == '6':
        muscle = 'chest'
        rewrite = False
    elif text == '7':
        muscle = 'forearms'
        rewrite = False
    elif text == '8':
        muscle = 'glutes'
        rewrite = False
    elif text == '9':
        muscle = 'hamstrings'
        rewrite = False
    elif text == '10':
        muscle = 'lats'
        rewrite = False
    elif text == '11':
        muscle = 'lower_back'
        rewrite = False
    elif text == '12':
        muscle = 'middle_back'
        rewrite = False
    elif text == '13':
        muscle = 'neck'
        rewrite = False
    elif text == '14':
        muscle = 'quadriceps'
        rewrite = False
    elif text == '15':
        muscle = 'traps'
        rewrite = False
    elif text == '16':
        muscle = 'triceps'
        rewrite = False
    
    if muscle != '' and rewrite is False:
        rewrite = True
        response = requests.get(f"{base_url}{muscle}", headers=header)
        exercises = response.json()
        exercise_list = []
        i = 0
        while i < len(exercises):
            exercise = exercises[i]
            exercise_list.append(exercise['name'])
            i += 1

        file = open('create.txt', 'w')
        file.write(str(exercise_list))