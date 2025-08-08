import streamlit as st
import random
import pandas as pd
from datetime import datetime
import os

# =========================
# 1️⃣ DATA MODEL
# =========================
class User:
    def __init__(self, name, health_goal, weight_kg, medical_conditions, allergies, skin_type, fitness_level):
        self.name = name
        self.health_goal = health_goal
        self.weight_kg = weight_kg
        self.medical_conditions = medical_conditions
        self.allergies = allergies
        self.skin_type = skin_type
        self.fitness_level = fitness_level

# =========================
# 2️⃣ AI LOGIC
# =========================
def generate_diet_plan(user):
    plan = ""

    if user.health_goal == "Weight Loss":
        plan += "🍽 **Weight Loss Diet Plan**\n\n"
        plan += "- 🍳 **Breakfast**: 2 boiled eggs + 1 slice whole-grain toast + green tea\n"
        plan += "- 🥗 **Mid-Morning Snack**: A handful of almonds or a fruit (apple/orange)\n"
        plan += "- 🍛 **Lunch**: Grilled chicken/fish or dal + 1 cup brown rice + salad + curd\n"
        plan += "- 🍵 **Evening Snack**: Roasted chana or sprouts chaat with lemon\n"
        plan += "- 🥦 **Dinner**: Mixed vegetable soup or sautéed veggies + 1 roti (no rice)\n"
        plan += "- 💧 Stay hydrated: At least 2.5–3 liters water/day\n"

    elif user.health_goal == "Muscle Gain":
        plan += "💪 **Muscle Gain Diet Plan**\n\n"
        plan += "- 🥚 **Breakfast**: 4 egg whites + oats + banana + peanut butter\n"
        plan += "- 🧀 **Mid-Morning**: Paneer cubes or protein shake with banana\n"
        plan += "- 🍚 **Lunch**: Chicken breast/tofu + rice/quinoa + boiled veggies\n"
        plan += "- 🥤 **Post-Workout**: Whey protein shake with a banana\n"
        plan += "- 🥘 **Dinner**: Lentils or grilled paneer + sweet potato + salad\n"
        plan += "- 🥛 **Before Bed**: Glass of milk with almonds\n"

    else:
        plan += "⚖️ **Maintenance Diet Plan**\n\n"
        plan += "- 🥣 Balanced meals with protein, carbs, and healthy fats\n"
        plan += "- 🥗 Include fiber: leafy greens, fruits, whole grains\n"
        plan += "- 🍶 Hydration: 2–3L water, include herbal teas\n"
        plan += "- ❌ Avoid fried foods, processed snacks\n"
        plan += "- 🍫 Occasional treats are okay, but avoid sugar overload\n"

    if "PCOD" in user.medical_conditions:
        plan += "\n⚠️ **Note for PCOD**: Avoid dairy, refined carbs, sugar. Include flax seeds and green tea.\n"

    if "Diabetes" in user.medical_conditions:
        plan += "\n⚠️ **Note for Diabetes**: Eat low GI foods. Avoid sugary fruits. Prefer whole grains.\n"

    if "Gluten" in user.allergies:
        plan += "\n🚫 **Note**: Gluten-free meals only. Use millet, rice, and corn-based alternatives.\n"

    return plan

def generate_workout_plan(user):
    if user.fitness_level == "Beginner":
        return "🏋️ **Beginner Workout Plan**\n- 20-min walk\n- 15-min yoga/stretch\n- Bodyweight squats, pushups (2 sets)"
    elif user.fitness_level == "Intermediate":
        return "💪 **Intermediate Workout Plan**\n- 30-min jog/cycling\n- Strength training (3 days/week)\n- Yoga on alternate days"
    else:
        return "🔥 **Advanced Workout Plan**\n- HIIT 4 times/week\n- Weight training 4 times/week\n- Mobility & flexibility drills"

def generate_health_tips(user):
    tips = [
        "🌞 Get 7-8 hrs of sleep",
        "🥦 Include greens in every meal",
        "🚰 Drink water before meals",
        "🧘‍♀️ Practice mindful eating"
    ]
    if user.skin_type == "Oily":
        tips.append("🧴 Wash face with salicylic acid facewash")
    elif user.skin_type == "Dry":
        tips.append("💧 Use moisturizer twice daily")
    elif user.skin_type == "Sensitive":
        tips.append("🌿 Avoid harsh exfoliants and fragrances")
    return "\n".join(tips)

def generate_chatbot_reply(user_input):
    if "fiber" in user_input.lower():
        return "🥕 To increase fiber: Add oats, lentils, leafy greens, and fruits like apples or pears."
    elif "protein" in user_input.lower():
        return "🍗 For protein: Include eggs, paneer, tofu, chicken, legumes, and yogurt."
    elif "hydration" in user_input.lower():
        return "💧 Aim for 8–10 glasses of water daily. Add coconut water or lemon water too."
    elif "skin" in user_input.lower():
        return "✨ For glowing skin: Hydrate well, use sunscreen, and eat antioxidant-rich foods like berries and tomatoes."
    elif "pcod" in user_input.lower():
        return "⚠️ For PCOD: Avoid sugar and dairy. Focus on high-fiber, low-GI foods. Exercise regularly."
    else:
        return "🤖 I'm here to help! Ask me about diet, fitness, skin, or health tips."

# =========================
# 3️⃣ MAIN APP
# =========================
def main():
    st.title("💚 AI Health & Fitness Tracker")

    with st.form("user_form"):
        name = st.text_input("Name")
        health_goal = st.selectbox("Health Goal", ["Weight Loss", "Muscle Gain", "Maintain Weight"])
        weight_kg = st.number_input("Weight (kg)", min_value=30, max_value=200)
        medical_conditions = st.multiselect("Medical Conditions", ["None", "Diabetes", "Hypertension", "PCOD"])
        allergies = st.multiselect("Allergies", ["None", "Dairy", "Gluten", "Nuts"])
        skin_type = st.selectbox("Skin Type", ["Oily", "Dry", "Sensitive"])
        fitness_level = st.selectbox("Fitness Level", ["Beginner", "Intermediate", "Advanced"])
        submitted = st.form_submit_button("Generate Plan")

    if submitted:
        user = User(name, health_goal, weight_kg, medical_conditions, allergies, skin_type, fitness_level)

        st.success(f"Welcome, {user.name}! Your personalized AI health plan is ready.")

        # Chatbot interaction
        chatbot_input = st.text_input("💬 Ask the AI Chatbot something (optional)")

        if chatbot_input:
            response = generate_chatbot_reply(chatbot_input)
            st.subheader("🤖 Chatbot Response")
            st.write(response)
        else:
            st.write("---")
            st.header(f"✨ Here are your personalized recommendations, {user.name}!")
            st.write(generate_diet_plan(user))
            st.write(generate_workout_plan(user))
            st.write(generate_health_tips(user))

if __name__ == "__main__":
    main()
def generate_chatbot_reply(query):
    query = query.lower()

    if "fiber" in query:
        return (
            "To increase fiber in your diet, eat:\n"
            "- Oats, barley, and brown rice\n"
            "- Vegetables like broccoli, carrots, spinach\n"
            "- Fruits like apples (with skin), pears, berries\n"
            "- Add flax seeds and chia seeds to smoothies or yogurt"
        )

    elif "protein" in query:
        return (
            "High-protein foods include:\n"
            "- Eggs, paneer, tofu, chicken, fish\n"
            "- Lentils, chickpeas, and kidney beans\n"
            "- Greek yogurt, milk, soy milk\n"
            "- Nuts like almonds and peanuts"
        )

    elif "pcod" in query or "pcos" in query:
        return (
            "For PCOD/PCOS:\n"
            "- Avoid dairy, sugar, and refined carbs\n"
            "- Include flax seeds, spearmint tea, and high-fiber veggies\n"
            "- Exercise daily and manage stress"
        )

    elif "diabetes" in query:
        return (
            "Diabetes Diet Tips:\n"
            "- Focus on low GI foods (whole grains, lentils, leafy greens)\n"
            "- Avoid fruit juices and white rice\n"
            "- Prefer small frequent meals"
        )

    elif "gain weight" in query or "muscle" in query:
        return (
            "To gain weight/muscle:\n"
            "- Eat calorie-dense foods like banana, oats, peanut butter, paneer\n"
            "- Strength training is key — focus on progressive overload\n"
            "- Consider protein shakes after workouts"
        )

    elif "skin" in query:
        return (
            "To improve skin health:\n"
            "- Drink 2.5–3L water daily\n"
            "- Include vitamin C (oranges), vitamin E (almonds), and omega-3s (flax/chia seeds)\n"
            "- Avoid sugar and junk food"
        )

    elif "sleep" in query:
        return (
            "Sleep Better:\n"
            "- Avoid screens 1 hour before bed\n"
            "- Maintain a sleep schedule\n"
            "- Try chamomile tea or meditation before sleep"
        )

    else:
        return (
            "Sorry, I couldn’t understand that. You can ask things like:\n"
            "- How to add more fiber?\n"
            "- Best food for PCOD?\n"
            "- How to gain weight?\n"
            "- Tips for glowing skin"
        )
