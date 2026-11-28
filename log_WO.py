import requests

def log_workout():
    
    workout = {}
    w_type = input("\nWhat kind of workout did you perform?\n")
    workout["userId"] = w_type
    w_date = input("\nWhat day did you perform this workout?\n")
    workout["slot"] = w_date
    workout["progress"] = {}

    warm_up = input('\nDid you warm up? (Yes/No)\n')
    if warm_up == "yes" or warm_up == "Yes":
        warm_up = input("What did you do to warm up?\n")
        workout["progress"]["Warm-Up"] = warm_up
    
    exercise_list = []
    done = False
    while done is False:
        exercise = {}
        exercise["Name"] = input('\nExercise name: ')
        exercise["Weight"] = input('Weight lifted: ')
        exercise["Sets"] = input('How many sets performed: ')
        exercise["Reps"] = input('Reps in each set: ')
        exercise_list.append(exercise)

        ask = input('Did you perform more exercises? (Yes/No) ')
        done = (ask == "No" or ask == "no")
    workout["progress"]["Exercises"] = exercise_list
    
    url = "http://localhost:3000/save"

    response = requests.post(url, json=workout)

    return
