function CaloriesculateMacros(weight, activity, goal){
    let Calories = 0
    /**
     * Caloriesculating Caloriesories based on lifestyle and goals
     * Lifestyle: 1-Sedentary 2-Moderately Active 3-Very Active
     * Goal: 1-Lose Weight 2-Maintain Weight 3-Gain Weight
     */
    if (activity === 1){
        if (goal === 1){
            Calories = weight * 11
        } else if (goal ===2){
            Calories = weight * 13
        } else {
            Calories = weight * 15
        }
    } else if (activity === 2){
        if (goal === 1){
            Calories = weight * 13
        } else if (goal ===2){
            Calories = weight * 15
        } else {
            Calories = weight * 19
        }
    } else {
        if (goal === 1){
            Calories = weight * 15
        } else if (goal ===2){
            Calories = weight * 17
        } else {
            Calories = weight * 20
        }
    }

    const Protein = Calories * 0.3 / 4
    const Carbs = Calories * 0.4 / 4
    const Fat = Calories * 0.3 / 9

    const macros = {Calories, Protein, Carbs, Fat}

    return macros
}

export default CaloriesculateMacros