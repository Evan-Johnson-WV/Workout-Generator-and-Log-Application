import time

def explain_exercise():
    done = False
    need_help = input("\nAre there any exercises you need help with? (Yes/No)\n")
    if need_help == "No" or need_help == "no":
        done = True
    while done is False:
        exercise = input("\nWhat exercise do you need help with? ")
        file = open('help.txt', 'w')
        file.write(exercise)
        file = open('help.txt', 'r')
        time.sleep(10)
        file = open('help.txt', 'r')
        print('\n', file.read())
        need_help = input("\nAre there more exercises you would like help with? (Yes/No) \n")
        if need_help == 'No' or need_help == "no":
            done = True
    return