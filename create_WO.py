import time

def create_workout():
    workout = input("""
What muscles would you like to target? Enter the number corresonding to your choice.
    1. Abdominals
    2. Abductors
    3. Adductors
    4. Biceps
    5. Calves
    6. Chest
    7. Forearms
    8. Glutes
    9. Hamstrings
    10. Lats
    11. Lower back
    12. Middle back
    13. Neck
    14. Quadriceps
    15. Traps
    16. Triceps
""")
    if workout != '1' and workout != '2' and workout != '3' and workout != '4' and workout != '5' and workout != '6' \
        and workout != '7' and workout != '8' and workout != '9' and workout != '10' and workout != '11' and workout != '12' \
        and workout != '13' and workout != '14' and workout != '15' and workout != '16' and workout != '17':
        return print("Invalid option, try again!")
    file = open('create.txt', 'w')
    file.write(workout)
    file = open('create.txt', 'r')
    text = file.read()
    while text == '1' or text == '2' or text == '3' or text == '4' or text == '5' or text == '6' or text == '7' or text == '8'\
        or text == '9' or text == '10' or text == '11' or text == '12' or text == '13' or text == '14' or text == '15'\
        or text == '16'or text == '':
        time.sleep(3)
        file = open('create.txt', 'r')
        text = file.read()
    return print(text)
