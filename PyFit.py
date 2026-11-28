from calc_macros import calculate_macros
from log_WO import log_workout
from find_WO import find_workout
from help_WO import explain_exercise
from create_WO import create_workout

def main():
    print('\n' * 100)
    print('\nWelcome to PyFit, the program made to help you achieve your fitness goals!')
    keep_going = True
    while keep_going is True:
        ask = input("""
What would you like to do? Enter the number correesponding to what you want:
    1. Log a workout
    2. See an old workout
    3. Get exercise suggestions
    4. Calculate Macros

""")
        
        if ask == '1':
            log_workout()
        
        elif ask == '2':
            find_workout()
        
        elif ask == '3':
            create_workout()
            
            explain_exercise()

        elif ask == '4':
            result = calculate_macros()
            print(f"You should strive to eat {result["Calories"]} calories, {result["Protein"]} g of protein, " \
                  f"{result["Carbs"]} g of carbohydrates, and {result["Fat"]} g of fat daily to reach your goals.")
        else:
            print("\nThat was not an option, try again!\n")
        
        ask2 = input("\nIs there anything else you need? (Yes/No)\n")
        if ask2 == "No" or ask2 == "no":
            print('\nThank you for getting fit with us!\n')
            keep_going = False
    
    return

main()