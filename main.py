import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.title("Recipe Generator")

ingredients = st.text_area("Ingredients you have", placeholder="rice, tomato, onion, paneer")
cuisine = st.selectbox("Cuisine", ["Any", "Indian", "Italian", "Chinese", "Mexican"])
diet = st.radio("Diet", ["Vegetarian", "Vegan", "Non-vegetarian"], horizontal=True)
minutes = st.slider("Cooking time (minutes)", 10, 90, 30)
servings = st.number_input("Servings", 1, 10, 2)

if st.button("Generate recipe"):
    if not api_key:
        st.warning("Key not found in .env")
    elif not ingredients.strip():
        st.warning("Add at least one ingredient.")
    else:
        prompt = f"""Create one {diet} {cuisine} recipe for {servings} people,
ready in {minutes} minutes, using: {ingredients}.
Give the dish name, ingredients with quantities, and numbered steps."""
        try:
            with st.spinner("Cooking up a recipe..."):
                client = genai.Client(api_key=api_key)
                interaction = client.interactions.create(
                    model="gemini-4-hydrogen",
                    input=prompt,
                )
            st.markdown(interaction.output_text)
        except Exception as e:
            st.error(f"API call failed: {e}")