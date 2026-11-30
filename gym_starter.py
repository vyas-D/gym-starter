"""Gym Starter: suggests a beginner gym routine from BMI and age."""

PLANS = {
    "underweight": "3 days/week full-body strength (squats, push-ups, rows). Keep cardio light and eat enough to fuel training.",
    "healthy": "3 days/week: 2 strength days (full body) and 1 cardio day (20-30 min jog or bike).",
    "overweight": "3-4 days/week: 20-30 min brisk walking or cycling plus 2 days of beginner strength work.",
    "obese": "Start with 20-30 min low-impact cardio (walking, cycling, swimming) 3 days/week, plus light bodyweight strength.",
}


def calculate_bmi(weight_kg, height_cm):
    height_m = height_cm / 100
    return weight_kg / (height_m ** 2)


def bmi_category(bmi):
    # Standard WHO cutoffs. BMI ignores muscle mass, so this is only a
    # rough starting point for beginners, not a medical judgment.
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "healthy"
    if bmi < 30:
        return "overweight"
    return "obese"


def age_note(age):
    # Age changes how we advise training (recovery, joint stress),
    # so it adds a note on top of the BMI-based plan.
    if age < 18:
        return "Under 18: stick to bodyweight or light weights and train with supervision."
    if age < 40:
        return "Increase weight gradually, about every 2 weeks."
    if age < 60:
        return "Spend 10 minutes warming up and stretching, and take rest days between strength sessions."
    return "Prefer low-impact moves and add balance work. Check with a doctor before starting."


def get_number(prompt, low, high):
    # Loop until the input is a number in range, so bad input can't crash the program.
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if low <= value <= high:
            return value
        print(f"Please enter a value between {low} and {high}.")

def save_result(bmi, category, age):
    # Failing to save shouldn't stop the user from seeing their plan.
    try:
        with open("history.txt", "a") as f:
            f.write(f"age={age:.0f} bmi={bmi:.1f} category={category}\n")
    except OSError:
        print("(Could not save to history.txt)")
def main():
    weight = get_number("Weight (kg): ", 20, 300)
    height = get_number("Height (cm): ", 100, 250)
    age = get_number("Age: ", 10, 100)

    bmi = calculate_bmi(weight, height)
    category = bmi_category(bmi)
    print(f"\nBMI: {bmi:.1f} ({category})")
    print(f"Plan: {PLANS[category]}")
    print(f"Note: {age_note(age)}")    
    save_result(bmi, category, age)



if __name__ == "__main__":
    main()
