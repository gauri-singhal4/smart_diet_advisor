# 🥗 Smart Diet Advisor for Indian Households

A **GenAI-powered web app** that creates simple, practical **Indian meal plans** based on:

- Goal → Lose / Maintain / Gain weight  
- Diet type → Veg / Non-veg / Eggitarian  
- Available ingredients in the kitchen  
- Constraints → e.g. *no fried food, low sugar, less spicy*

The app uses:

- **Streamlit** for the web UI  
- **Groq Llama 3.1 8B Instant** as the GenAI model  
- A small **Indian food knowledge base** + simple calorie logic  

---

##  Features

-  User-friendly web interface (built with Streamlit)  
-  Accepts **goal**, **diet type**, **ingredients** and **constraints**  
-  Computes a rough **daily calorie target** and splits it across meals  
-  Uses **GenAI (Groq LLM)** to:
  - Generate a one-day meal plan (Breakfast, Lunch, Snack, Dinner)
  - Suggest Indian dishes using available ingredients
  - Provide short, easy-to-understand explanations
-  Has a **rule-based fallback** plan if the LLM is not available  
-  Designed for **Indian households** – roti, dal, sabzi, khichdi, poha, etc.

---

##  Project Structure

```text
smart_diet_advisor/
│
├─ app.py              # Streamlit app (UI)
├─ diet_logic.py       # Calorie logic + prompt builder + fallback plan
├─ genai_client.py     # Groq LLM integration + fallback handling
├─ requirements.txt    # Python dependencies
└─ README.md           # Project documentation
