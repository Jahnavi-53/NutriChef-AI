import streamlit as st
from modules.api import search_meals, get_recipe_details

st.set_page_config(
    page_title="NutriChef AI",
    page_icon="🍽️",
    layout="wide"
)

# ---------------- Session State ----------------

if "page" not in st.session_state:
    st.session_state.page = "home"

if "selected_meal" not in st.session_state:
    st.session_state.selected_meal = None

if "meals" not in st.session_state:
    st.session_state.meals = []

# ---------------- Helper Function ----------------

def quick_search(food_name):
    meals = search_meals(food_name)

    if meals:
        st.session_state.meals = meals
    else:
        st.session_state.meals = []

# ---------------- Home Page ----------------

if st.session_state.page == "home":

    st.title("🍽️ NutriChef AI")
    st.caption("AI Powered Smart Cooking Assistant")

    st.divider()

    st.subheader("🔥 Popular Foods")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        if st.button("🐟 Fish"):
            quick_search("fish")

        if st.button("🍝 Pasta"):
            quick_search("pasta")

        if st.button("🥩 Beef"):
            quick_search("beef")

    with col2:

        if st.button("🍗 Chicken"):
            quick_search("chicken")

        if st.button("🥚 Egg"):
            quick_search("egg")

        if st.button("🍤 Shrimp"):
            quick_search("shrimp")

    with col3:

        if st.button("🧀 Paneer"):
            quick_search("paneer")

        if st.button("🍄 Mushroom"):
            quick_search("mushroom")

        if st.button("🥔 Potato"):
            quick_search("potato")

    with col4:

        if st.button("🍅 Tomato"):
            quick_search("tomato")

        if st.button("🌽 Corn"):
            quick_search("corn")

        if st.button("🥦 Broccoli"):
            quick_search("broccoli")

    st.divider()

    food = st.text_input(
        "🔍 Search Ingredient",
        placeholder="Fish, Chicken, Beef..."
    )

    if st.button("🔍 Search", use_container_width=True):

        meals = search_meals(food)

        if meals:
            st.session_state.meals = meals
        else:
            st.session_state.meals = []

    if st.session_state.meals:

        st.subheader("🍽️ Recipes")
        st.caption(f"{len(st.session_state.meals)} recipes found")

        meals = st.session_state.meals

        for row in range(0, len(meals), 3):

            cols = st.columns(3)

            for col, meal in zip(cols, meals[row:row+3]):

                with col:

                    with st.container(border=True):

                        st.image(
                            meal["strMealThumb"],
                            width=230
                        )

                        st.markdown(
                            f"### 🍽️ {meal['strMeal']}"
                        )

                        if st.button(
                            "👀 View Recipe",
                            key=meal["idMeal"],
                            use_container_width=True
                        ):

                            st.session_state.selected_meal = meal["idMeal"]
                            st.session_state.page = "recipe"
                            st.rerun()
                            # ---------------- Recipe Page ----------------

else:

    details = get_recipe_details(
        st.session_state.selected_meal
    )

    if details:

        if st.button("⬅ Back", use_container_width=True):

            st.session_state.page = "home"
            st.rerun()

        st.title(details["strMeal"])

        st.image(
            details["strMealThumb"],
            width=500
        )

        col1, col2 = st.columns(2)

        with col1:
            st.info(f"🌍 Area : {details['strArea']}")

        with col2:
            st.info(f"🥘 Category : {details['strCategory']}")

        st.divider()

        st.subheader("🥘 Ingredients")

        ingredients = []

        for i in range(1, 21):

            ingredient = details.get(f"strIngredient{i}")
            measure = details.get(f"strMeasure{i}")

            if ingredient and ingredient.strip():

                ingredients.append(
                    f"✅ {measure} {ingredient}"
                )

        col1, col2 = st.columns(2)

        half = (len(ingredients) + 1) // 2

        with col1:

            for item in ingredients[:half]:

                st.write(item)

        with col2:

            for item in ingredients[half:]:

                st.write(item)

        st.divider()

        st.subheader("👨‍🍳 Instructions")

        st.write(details["strInstructions"])

        st.divider()

        st.subheader("❤️ Health Benefits")

        category = details["strCategory"].lower()

        benefits = {
            "seafood": [
                "🐟 Rich in Protein",
                "❤️ Supports Heart Health",
                "🧠 High in Omega-3 Fatty Acids",
                "🦴 Good for Bones"
            ],
            "chicken": [
                "💪 High Protein",
                "🏋️ Helps Build Muscles",
                "⚡ Boosts Energy",
                "🍽️ Keeps You Full Longer"
            ],
            "beef": [
                "💪 Rich in Protein",
                "🩸 High in Iron",
                "🧬 Rich in Vitamin B12",
                "⚡ Supports Energy Production"
            ],
            "vegetarian": [
                "🥗 Rich in Fiber",
                "❤️ Supports Heart Health",
                "🦴 Contains Essential Vitamins",
                "🌿 Good for Digestion"
            ]
        }

        found = False

        for key in benefits:

            if key in category:

                for item in benefits[key]:

                    st.success(item)

                found = True
                break

        if not found:

            st.info(
                "🥗 This recipe provides important nutrients and can be part of a balanced diet."
            )

        st.divider()

        st.subheader("🤖 AI Assistant")

        question = st.text_input(
            "Ask something about this recipe",
            placeholder="Is this recipe healthy?"
        )

        if st.button("Ask AI"):

            if question.strip() == "":

                st.warning("Please enter a question.")

            else:

                st.info(
                    "🤖 AI integration will be added in the next step using Gemini AI."
                )