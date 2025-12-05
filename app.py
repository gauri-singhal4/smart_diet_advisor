import streamlit as st
from genai_client import generate_meal_plan

st.set_page_config(
    page_title="Smart Indian Diet Advisor",
    page_icon="🥗",
    layout="centered"
)

st.title("🥗 Smart Diet Advisor for Indian Households")
st.write(
    "This app helps you generate a simple Indian meal plan based on your goal, "
    "diet type and available ingredients. It is designed to be understandable for everyone."
)

with st.sidebar:
    st.header("User Profile")
    goal = st.selectbox(
        "What is your goal?",
        ["Lose Weight", "Maintain Weight", "Gain Weight"],
        index=0
    )

    diet_type = st.selectbox(
        "Diet type",
        ["Veg", "Non-Veg", "Eggitarian"],
        index=0
    )

    ingredients_text = st.text_area(
        "Available ingredients in your kitchen (comma-separated)",
        value="atta, rice, dal, paneer, tomato, onion, curd, vegetables"
    )

    constraints = st.text_input(
        "Any constraints? (e.g. no fried food, low spice, no sugar)",
        value="no fried food, low sugar"
    )

    generate_button = st.button("Generate Meal Plan")

if generate_button:
    with st.spinner("Preparing your personalized Indian meal plan..."):
        ingredients_list = [i.strip() for i in ingredients_text.split(",") if i.strip()]

        meal_plan_text, meal_targets = generate_meal_plan(
            goal=goal,
            diet_type=diet_type,
            ingredients=ingredients_list,
            constraints=constraints,
        )

    st.subheader("Your Meal Plan")
    st.markdown(meal_plan_text)

    st.subheader("Approximate Meal-wise Calories")
    st.write(meal_targets)

    st.info(
        "Note: This is a simple advisory tool for educational purposes and does not replace professional medical advice."
    )
else:
    st.info("Fill the details in the sidebar and click **Generate Meal Plan** to get started.")
