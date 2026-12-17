import streamlit as st
from google import genai

MODEL = "gemini-4-hydrogen"  # use the model name that works for you

st.title("Recipe Generator")

api_key = st.sidebar.text_input("Gemini API key", type="password")

ingredients = st.text_area("Ingredients you have", placeholder="rice, tomato, onion, paneer")
cuisine = st.selectbox("Cuisine", ["Any", "Indian", "Italian", "Chinese", "Mexican"])
diet = st.radio("Diet", ["Vegetarian", "Vegan", "Non-vegetarian"], horizontal=True)
minutes = st.slider("Cooking time (minutes)", 10, 90, 30)
servings = st.number_input("Servings", 1, 10, 2)

if st.button("Generate recipe"):
    if not api_key:
        st.warning("Enter your API key in the sidebar.")
    elif not ingredients.strip():
        st.warning("Add at least one ingredient.")
    else:
        prompt = f"""Create one {diet} recipe.
Cuisine: {cuisine}
Ingredients available: {ingredients}
Time limit: {minutes} minutes
Servings: {servings}

Give the dish name, an ingredient list with quantities, and numbered steps.
You may add basic pantry items like oil, salt and spices."""

        try:
            with st.spinner("Cooking up a recipe..."):
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(model=MODEL, contents=prompt)
            st.session_state.recipe = response.text
        except Exception as e:
            st.error(f"API call failed: {e}")

# Kept in session_state so the recipe stays after other clicks
if "recipe" in st.session_state:
    st.markdown(st.session_state.recipe)
    st.download_button("Save recipe", st.session_state.recipe, "recipe.txt")