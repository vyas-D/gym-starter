def calculate_bmi(weight_kg, height_cm):
    height_m = height_cm / 100
    return weight_kg / (height_m ** 2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "healthy"
    if bmi < 30:
        return "overweight"
    return "obese"

PLANS = {
    "underweight": "3 days/week full-body strength (squats, push-ups, rows). Keep cardio light and eat enough to fuel training.",
    "healthy": "3 days/week: 2 strength days (full body) and 1 cardio day (20-30 min jog or bike).",
    "overweight": "3-4 days/week: 20-30 min brisk walking or cycling plus 2 days of beginner strength work.",
    "obese": "Start with 20-30 min low-impact cardio (walking, cycling, swimming) 3 days/week, plus light bodyweight strength.",
}

print(PLANS[bmi_category(calculate_bmi(70, 175))])
