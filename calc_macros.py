import requests

def calculate_macros():
    
    weight = ''
    while not weight.isdigit():
        weight = input("\nWhat is your current body weight in lbs?\n")
        if not weight.isdigit():
            print("You entered an incorrect weight, try again!")
    weight = float(weight)

    n = 0
    while n == 0:
        activity = input("""How would you describe how active you are? Enter the number corresponding to your activity:
    1. Sedentary (Minimal Exercise)
    2. Moderately Active (3-4 times/week)
    3. Very Active (5-7 times/week)
""")
        if activity != '1' and activity != '2' and activity != '3':
            print('Invalid entry: enter 1, 2, or 3 depending on your activity.')
        else:
            n = 1
    activity = int(activity)

    m = 0
    while m == 0:
        goal = input("""What is your fitness goal? Enter the number corresponding to your goal:
    1. Lose Weight
    2. Maintain Weight
    3. Gain Weight
""")
        if goal != '1' and goal != '2' and goal != '3':
            print('Invalid entry: enter 1, 2, or 3 depending on your fitness goal.')
        else: 
            m = 1
    goal = int(goal)
    
    # Sending request
    url = 'http://localhost:3001/macro'
    data = {
        "weight": weight,
        "activity": activity,
        "goal": goal
    }
    response = requests.post(url, json=data)

    return response.json()
