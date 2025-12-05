import os
import requests
from dotenv import load_dotenv

from diet_logic import (
    build_meal_plan_prompt,
    simple_rule_based_plan,
    estimate_daily_calories,
    split_meals,
)

# Load environment variables from .env
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()

# Using the working model (you already tested it)
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL_NAME = "llama-3.1-8b-instant"


def _call_groq_llm(system_prompt: str, user_prompt: str) -> str:
    """
    Helper to call the Groq Chat Completions API.
    Returns the model's text response.
    """
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not set. Please add it to .env or deployment secrets.")

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": GROQ_MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_prompt},
        ],
        "temperature": 0.7,
    }

    response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=40)
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"]


def generate_meal_plan(
    goal: str,
    diet_type: str,
    ingredients: list[str],
    constraints: str,
) -> tuple[str, dict]:
    """
    Main function used by app.py.
    1. Calculates daily calorie target & splits into meals.
    2. Builds a detailed prompt.
    3. Calls Groq LLM to generate a meal plan.
    4. Falls back to rule-based plan if anything fails.

    Returns:
        meal_plan_text (str), meal_targets (dict)
    """

    # 1. Calorie logic
    total_cal = estimate_daily_calories(goal)
    meal_targets = split_meals(total_cal)

    # 2. Build LLM prompt
    user_prompt = build_meal_plan_prompt(
        goal=goal,
        diet_type=diet_type,
        ingredients=ingredients,
        constraints=constraints,
        meal_targets=meal_targets,
    )

    system_prompt = (
        "You are a helpful Indian diet planner. "
        "You create practical, home-style Indian meal plans that use common ingredients, "
        "are easy to cook, and respect the user's goal, diet type, and constraints. "
        "Keep the language simple and realistic for Indian households."
    )

    # 3. Try Groq, else fallback
    try:
        if GROQ_API_KEY:
            meal_plan = _call_groq_llm(system_prompt, user_prompt)
        else:
            raise ValueError("Missing GROQ_API_KEY")
    except Exception as e:
        print(f"[WARN] Groq call failed. Using fallback. Details: {e}")
        meal_plan = simple_rule_based_plan(goal, diet_type, ingredients, meal_targets)

    return meal_plan, meal_targets
