import pandas as pd

# Simple Indian food lookup table (you can extend this anytime)
food_data = [
    {"item": "roti", "calories": 80, "protein": 3, "carbs": 15, "fat": 1},
    {"item": "dal", "calories": 120, "protein": 7, "carbs": 18, "fat": 2},
    {"item": "rice", "calories": 130, "protein": 2, "carbs": 28, "fat": 0},
    {"item": "sabzi", "calories": 100, "protein": 3, "carbs": 10, "fat": 4},
    {"item": "paneer", "calories": 260, "protein": 18, "carbs": 8, "fat": 20},
    {"item": "curd", "calories": 60, "protein": 3, "carbs": 5, "fat": 3},
    {"item": "poha", "calories": 150, "protein": 4, "carbs": 30, "fat": 3},
    {"item": "upma", "calories": 180, "protein": 5, "carbs": 30, "fat": 5},
    {"item": "idli", "calories": 70, "protein": 2, "carbs": 15, "fat": 0},
    {"item": "sambar", "calories": 90, "protein": 4, "carbs": 12, "fat": 3},
]

food_df = pd.DataFrame(food_data)


def estimate_daily_calories(goal: str) -> int:
    """Very rough daily calorie estimate based on goal (demo only)."""
    goal = (goal or "").lower()
    if "lose" in goal:
        return 1500
    if "gain" in goal:
        return 2200
    # default: maintain
    return 1800


def split_meals(total_cal: int) -> dict:
    """Split daily calories into meals."""
    return {
        "Breakfast": int(total_cal * 0.25),
        "Lunch": int(total_cal * 0.35),
        "Evening Snack": int(total_cal * 0.15),
        "Dinner": int(total_cal * 0.25),
    }


def build_meal_plan_prompt(goal: str,
                           diet_type: str,
                           ingredients: list[str],
                           constraints: str,
                           meal_targets: dict) -> str:
    """Build a prompt string to send to a GenAI model."""
    ingredients_clean = ", ".join([i.strip() for i in ingredients if i.strip()])
    prompt = f"""
You are a diet planner for Indian households.

User goal: {goal}
Diet type: {diet_type}
Available ingredients: {ingredients_clean}
Constraints: {constraints}

Daily calorie target (approx): {sum(meal_targets.values())} kcal
Meal-wise calorie targets (approx): {meal_targets}

Create a one-day Indian meal plan with:
- Breakfast
- Lunch
- Evening Snack
- Dinner

For each meal, provide:
1) Dish name (using Indian recipes)
2) Very short recipe / preparation steps (2–3 lines)
3) Rough calories
4) A one-line explanation why this is suitable for the user's goal.

Keep the language simple and friendly. Use typical Indian home-style dishes and try to use the available ingredients as much as possible.
Do NOT use bullet markers like '-' or '*', instead number each meal as 1), 2), 3), 4).
"""
    return prompt


def simple_rule_based_plan(goal: str,
                           diet_type: str,
                           ingredients: list[str],
                           meal_targets: dict) -> str:
    """
    Fallback: simple hard-coded plan if no real GenAI is available.
    This is just so the app always shows something.
    """
    goal_text = "weight loss" if "lose" in (goal or "") else "maintenance" if "maintain" in (goal or "") else "weight gain"
    ing_text = ", ".join([i.strip() for i in ingredients if i.strip()]) or "basic Indian ingredients"

    plan = f"""
1) Breakfast:
   Dish: Vegetable Poha + Curd
   Description: Light poha cooked with onions, tomatoes and peas, served with a small bowl of curd.
   Approx Calories: {meal_targets.get("Breakfast", 400)} kcal
   Reason: Suitable for {goal_text} with a balance of carbs and a little protein.

2) Lunch:
   Dish: 2 Roti + Dal + Mixed Veg Sabzi
   Description: Whole wheat rotis with one bowl of dal and a bowl of seasonal mixed veg sabzi cooked with less oil.
   Approx Calories: {meal_targets.get("Lunch", 600)} kcal
   Reason: Typical Indian home lunch that is filling, includes protein from dal and fibre from vegetables.

3) Evening Snack:
   Dish: Roasted Chana + Green Tea
   Description: A handful of roasted chana along with unsweetened green tea.
   Approx Calories: {meal_targets.get("Evening Snack", 200)} kcal
   Reason: High in fibre and protein, low in calories, helps manage cravings.

4) Dinner:
   Dish: Vegetable Khichdi + Salad
   Description: Light moong dal khichdi made with rice and vegetables, served with cucumber–tomato salad.
   Approx Calories: {meal_targets.get("Dinner", 500)} kcal
   Reason: Easy to digest, good for {goal_text}, and works well for dinner.

(Planned using available ingredients: {ing_text})
"""
    return plan
